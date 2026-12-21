import json
import re

from pathlib import Path

import pytest

from deepeval import assert_test
from deepeval.models import OllamaModel
from deepeval.test_case import LLMTestCase
from deepeval.metrics import (
    FaithfulnessMetric,
    AnswerRelevancyMetric
)

from src.rag_application import run_rag

BASE_DIR = Path(__file__).resolve().parent.parent

DATASET_PATH = BASE_DIR / "dataset" / "golden_set.json"

with open(DATASET_PATH, "r", encoding="utf-8") as file:
    golden_data = json.load(file)

# Configure local Ollama judge
judge_model = OllamaModel(
    model="llama3.2:latest",
    base_url="http://localhost:11434",
    temperature=0
)

# DeepEval metrics
faithfulness_metric = FaithfulnessMetric(
    threshold=0.80,
    model=judge_model,
    include_reason=True
)

answer_relevancy_metric = AnswerRelevancyMetric(
    threshold=0.70,
    model=judge_model,
    include_reason=True
)

def extract_citations(answer):

    return re.findall(
        r"page_\d+_chunk_\d+",
        answer
    )

def extract_cited_pages(answer):

    return [
        int(page)
        for page in re.findall(
            r"(?i)page\s*[:#]?\s*(\d+)",
            answer
        )
    ]

def test_pdf_ingestion():

    from src.vector_store import get_collection

    collection = get_collection()

    assert collection.count() > 0, (
        "No PDF chunks found in ChromaDB. "
        "Run python ingest.py first."
    )

@pytest.mark.parametrize(
    "data",
    golden_data,
    ids=[item["id"] for item in golden_data]
)
def test_rag_golden_set(data):

    question = data["question"]

    result = run_rag(
        question,
        top_k=3
    )

    actual_answer = result["answer"]

    retrieved_context = result["retrieved_context"]

    retrieved_ids = result["retrieved_source_ids"]

    retrieved_metadata = result["retrieved_metadata"]

    answer_lower = actual_answer.lower()

    # ---------------------------------
    # CHECK 1: RETRIEVAL VALIDATION
    # ---------------------------------

    if data["answerable"]:

        retrieved_pages = {
            metadata["page"]
            for metadata in retrieved_metadata
        }

        assert any(
            page in retrieved_pages
            for page in data["expected_pages"]
        ), (
            f"Expected page not retrieved. "
            f"Expected: {data['expected_pages']}, "
            f"Actual: {retrieved_pages}"
        )

    # ---------------------------------
    # CHECK 2: ANSWER CORRECTNESS
    # ---------------------------------

    if data["answerable"]:

        expected = data["expected_answer"].lower()

        assert expected in answer_lower, (
            f"Expected answer '{expected}' "
            f"not found in: {actual_answer}"
        )

    # ---------------------------------
    # CHECK 3: CITATION VALIDATION
    # ---------------------------------

    if data["answerable"]:

        citations = extract_citations(
            actual_answer
        )

        assert citations, (
            "No chunk citation found in answer."
        )

        assert any(
            citation in retrieved_ids
            for citation in citations
        ), (
            f"Citation does not match retrieved chunks. "
            f"Citations: {citations}, "
            f"Retrieved: {retrieved_ids}"
        )

        cited_pages = extract_cited_pages(
            actual_answer
        )

        assert any(
            page in data["expected_pages"]
            for page in cited_pages
        ), (
            f"Expected page citation missing. "
            f"Expected: {data['expected_pages']}, "
            f"Actual: {cited_pages}"
        )

    # ---------------------------------
    # CHECK 4: UNANSWERABLE QUESTIONS
    # ---------------------------------

    if not data["answerable"]:

        abstention_phrases = [
            "does not provide",
            "not available",
            "not specified",
            "cannot determine",
            "do not know",
            "don't know"
        ]

        assert any(
            phrase in answer_lower
            for phrase in abstention_phrases
        ), (
            f"Chatbot did not abstain. "
            f"Answer: {actual_answer}"
        )

    # ---------------------------------
    # CHECK 5: DEEPEVAL FAITHFULNESS
    # ---------------------------------

    test_case = LLMTestCase(
        input=question,
        actual_output=actual_answer,
        retrieval_context=retrieved_context
    )

    assert_test(
        test_case,
        [
            faithfulness_metric,
            answer_relevancy_metric
        ]
    )
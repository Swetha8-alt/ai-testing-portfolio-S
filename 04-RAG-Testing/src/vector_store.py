from pathlib import Path

import chromadb
import requests

from src.document_loader import load_pdf
from src.chunking import create_chunks


BASE_DIR = Path(__file__).resolve().parent.parent

DB_PATH = BASE_DIR / "chroma_db"

COLLECTION_NAME = "airline_baggage_policy"

OLLAMA_URL = "http://localhost:11434"
EMBEDDING_MODEL = "nomic-embed-text:latest"


def embed_texts(texts):
    if isinstance(texts, str):
        texts = [texts]

    response = requests.post(
        f"{OLLAMA_URL}/api/embed",
        json={
            "model": EMBEDDING_MODEL,
            "input": texts,
        },
        timeout=120,
    )
    response.raise_for_status()
    embeddings = response.json().get("embeddings")
    if not embeddings:
        raise RuntimeError("Ollama returned no embeddings.")
    return embeddings


# Persistent ChromaDB client
client = chromadb.PersistentClient(
    path=str(DB_PATH)
)


def get_collection():

    return client.get_or_create_collection(
        name=COLLECTION_NAME,
        metadata={
            "hnsw:space": "cosine"
        }
    )


def ingest_documents():

    print("Reading PDF...")

    pages = load_pdf()

    print("Creating text chunks...")

    chunks = create_chunks(
        pages,
        chunk_size=500,
        overlap=100
    )

    if not chunks:
        raise ValueError("No chunks created from PDF.")

    collection = get_collection()

    # Replace existing contents during a full re-ingestion
    if collection.count() > 0:
        client.delete_collection(COLLECTION_NAME)
        collection = get_collection()

    ids = []
    texts = []
    metadatas = []

    for chunk in chunks:

        ids.append(chunk["id"])

        texts.append(chunk["text"])

        metadatas.append({
            "source": "baggage_policy.pdf",
            "page": chunk["page"],
            "chunk_id": chunk["id"]
        })

    print("Generating embeddings...")

    embeddings = embed_texts(texts)

    collection.add(
        ids=ids,
        documents=texts,
        metadatas=metadatas,
        embeddings=embeddings
    )

    print(
        f"Successfully ingested {len(chunks)} chunks."
    )


def retrieve_documents(question, top_k=3):

    collection = get_collection()

    if collection.count() == 0:
        raise RuntimeError(
            "ChromaDB is empty. Run python ingest.py first."
        )

    query_embedding = embed_texts(question)[0]

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=min(top_k, collection.count()),
        include=[
            "documents",
            "metadatas",
            "distances"
        ]
    )

    retrieved_docs = []

    for i, doc_id in enumerate(results["ids"][0]):

        retrieved_docs.append({
            "id": doc_id,
            "text": results["documents"][0][i],
            "metadata": results["metadatas"][0][i],
            "distance": results["distances"][0][i]
        })

    return retrieved_docs

import json
from pathlib import Path

from agents.llm_helper import ask_llm


def test_case_agent(analysis):

    prompt = f"""
You are a Senior QA Test Engineer.

Analyze these airline baggage requirements:

{json.dumps(analysis, indent=2)}

Generate test cases for baggage fee calculation.

Rules:
1. Domestic allowance is 15 kg.
2. International allowance is 23 kg.
3. Excess charge is Rs.500 per kg.
4. Fee = max(0, baggage weight - allowance) * 500.
5. Do not invent business rules.
6. Use integer baggage weights only.
7. Include positive and boundary scenarios.
8. Include negative scenarios where applicable.
9. Include domestic and international cases.

Return JSON in this exact structure:

{{
  "test_cases": [
    {{
      "test_case_id": "TC001",
      "requirement_id": "P01",
      "scenario": "Domestic baggage within allowance",
      "trip_type": "domestic",
      "weight_kg": 15,
      "expected_fee": 0,
      "category": "boundary"
    }}
  ]
}}

Generate at least 8 test cases.
Return JSON only.
"""

    result = ask_llm(prompt)

    output_path = Path(
        "test_cases/generated_test_cases.json"
    )

    output_path.parent.mkdir(
        parents=True, exist_ok=True
    )

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(result, file, indent=4)

    print("\nTest Cases Generated")

    return result

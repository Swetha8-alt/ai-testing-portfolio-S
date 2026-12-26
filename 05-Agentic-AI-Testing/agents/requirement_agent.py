
import json
from pathlib import Path


def requirement_agent():

    file_path = Path(
        "requirements/baggage_requirements.json"
    )

    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    rules = data["business_rules"]

    analysis = {
        "story_id": data["story_id"],
        "project": data["project"],
        "testable_requirements": data["requirements"],
        "business_rules": rules,
        "test_areas": [
            "Positive testing",
            "Negative testing",
            "Boundary testing",
            "Calculation validation",
            "Policy validation"
        ],
        "ambiguities": [
            "Fractional excess baggage rounding is not specified",
            "Maximum baggage weight is not specified"
        ]
    }

    print("\nRequirement Analysis Completed")

    print(json.dumps(analysis, indent=4))

    return analysis

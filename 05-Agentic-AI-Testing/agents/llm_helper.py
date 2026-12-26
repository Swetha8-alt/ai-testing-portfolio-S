
import requests
import json

from config.settings import (
    OLLAMA_MODEL,
    OLLAMA_BASE_URL
)


def ask_llm(prompt):

    url = f"{OLLAMA_BASE_URL}/api/chat"

    payload = {
        "model": OLLAMA_MODEL,
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are an experienced QA Architect. "
                    "Generate accurate test cases. "
                    "Do not invent business rules. "
                    "Return valid JSON only."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        "format": "json",
        "stream": False,
        "options": {
            "temperature": 0
        }
    }

    response = requests.post(
        url,
        json=payload,
        timeout=180
    )

    response.raise_for_status()

    result = response.json()

    return json.loads(
        result["message"]["content"]
    )

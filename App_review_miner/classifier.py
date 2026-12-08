
import os
import json
from groq import Groq
from dotenv import load_dotenv

# Load API key from .env
load_dotenv()

VALID_CATEGORIES = {
    "Bug",
    "Feature Request",
    "Praise",
    "Other"
}

def classify_reviews(reviews):

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError(
            "Groq API key is not configured. Check your .env file."
        )

    client = Groq(api_key=api_key)

    all_classifications = []

    # Process 20 reviews at a time
    batch_size = 20

    for start in range(0, len(reviews), batch_size):

        batch = reviews[start:start + batch_size]

        prompt = f"""
Classify every app review into exactly one category:

Bug
Feature Request
Praise
Other

Rules:
- Use only these four categories.
- Copy each review_id exactly.
- Return one classification for every review.
- Do not add explanations.
- Return the classifications in the required JSON structure.

Reviews:
{json.dumps(batch, ensure_ascii=False)}
"""

        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",

            messages=[
                {
                    "role": "system",
                    "content": "You classify app reviews. Follow the JSON schema exactly."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],

            temperature=0,
            max_completion_tokens=4096,

            response_format={
                "type": "json_schema",
                "json_schema": {
                    "name": "review_classification",
                    "strict": True,
                    "schema": {
                        "type": "object",
                        "properties": {
                            "classifications": {
                                "type": "array",
                                "items": {
                                    "type": "object",
                                    "properties": {
                                        "review_id": {
                                            "type": "string"
                                        },
                                        "category": {
                                            "type": "string",
                                            "enum": [
                                                "Bug",
                                                "Feature Request",
                                                "Praise",
                                                "Other"
                                            ]
                                        }
                                    },
                                    "required": [
                                        "review_id",
                                        "category"
                                    ],
                                    "additionalProperties": False
                                }
                            }
                        },
                        "required": ["classifications"],
                        "additionalProperties": False
                    }
                }
            }
        )

        content = response.choices[0].message.content

        if not content:
            raise ValueError("The AI returned an empty response.")

        result = json.loads(content)

        batch_results = result.get("classifications", [])

        # Check that every review was classified exactly once
        expected_ids = [str(item["review_id"]) for item in batch]
        returned_ids = [
            str(item["review_id"]) for item in batch_results
        ]

        if sorted(expected_ids) != sorted(returned_ids):
            raise ValueError(
                f"Missing, extra, or duplicate review IDs in batch {start // batch_size + 1}."
            )

        for item in batch_results:
            if item["category"] not in VALID_CATEGORIES:
                raise ValueError("AI returned an invalid category.")

        all_classifications.extend(batch_results)

    return {
        "classifications": all_classifications
    }


import os
import json
import re

from dotenv import load_dotenv
from ibm_watsonx_ai import Credentials
from ibm_watsonx_ai.foundation_models import ModelInference

load_dotenv()

IBM_API_KEY = os.getenv("IBM_API_KEY")
IBM_URL = os.getenv("IBM_URL")
IBM_PROJECT_ID = os.getenv("IBM_PROJECT_ID")

print("IBM API KEY loaded:", bool(IBM_API_KEY))
print("IBM URL loaded:", bool(IBM_URL))
print("IBM PROJECT ID loaded:", bool(IBM_PROJECT_ID))


credentials = Credentials(
    url=IBM_URL,
    api_key=IBM_API_KEY
)

model = ModelInference(
    model_id="ibm/granite-4-h-small",
    credentials=credentials,
    project_id=IBM_PROJECT_ID
)


def parse_ai_response(response):

    try:
        response = response.strip()

        response = re.sub(
            r"```json\s*|```\s*",
            "",
            response,
            flags=re.IGNORECASE
        )

        start = response.find("{")
        end = response.rfind("}")

        if start == -1 or end == -1:
            raise ValueError("No JSON object found")

        json_text = response[start:end + 1]

        data = json.loads(json_text)

        return {
            "title": data.get("title", "Maintenance Analysis"),
            "why": data.get("why", ""),
            "causes": data.get("causes", []),
            "solutions": data.get("solutions", []),
            "prevention": data.get("prevention", []),
            "safety": data.get("safety", []),
            "severity": data.get("severity", "Unknown"),
            "severity_reason": data.get("severity_reason", "")
        }

    except Exception as e:

        print("AI JSON PARSING ERROR:", str(e))
        print("RAW AI RESPONSE:", repr(response))

        return {
            "title": "Maintenance Analysis",
            "why": "AI response could not be parsed.",
            "causes": [],
            "solutions": [],
            "prevention": [],
            "safety": [],
            "severity": "Unknown",
            "severity_reason": "Please try again."
        }


def ask_ai(failure_type):

    prompt = f"""
You are an industrial predictive maintenance expert.

A machine learning model detected:

Failure Type: {failure_type}

Create a detailed maintenance report.

Return ONLY valid JSON.
Do not use Markdown.
Do not add text before or after JSON.

Use exactly these fields:

{{
    "title": "Maintenance Analysis for {failure_type}",
    "why": "Explain why this failure may occur.",
    "causes": [
        "Cause 1",
        "Cause 2",
        "Cause 3",
        "Cause 4"
    ],
    "solutions": [
        "Solution 1",
        "Solution 2",
        "Solution 3",
        "Solution 4"
    ],
    "prevention": [
        "Preventive action 1",
        "Preventive action 2",
        "Preventive action 3",
        "Preventive action 4"
    ],
    "safety": [
        "Safety precaution 1",
        "Safety precaution 2",
        "Safety precaution 3"
    ],
    "severity": "High",
    "severity_reason": "Explain why the severity level was selected."
}}

Rules:
- Use simple English.
- Give practical industrial maintenance information.
- Do not invent sensor readings.
- Severity must be Low, Medium, or High.
- Return valid JSON only.
"""

    try:

        response = model.generate_text(
            prompt=prompt,
            params={
                "max_new_tokens": 1200,
                "temperature": 0.3
            }
        )

        print("RAW AI RESPONSE:", repr(response))

        return parse_ai_response(response)

    except Exception as e:

        print("IBM AI ERROR:", str(e))

        return {
            "title": "AI Maintenance Report",
            "why": "Unable to generate AI analysis.",
            "causes": [],
            "solutions": [],
            "prevention": [],
            "safety": [],
            "severity": "Unknown",
            "severity_reason": str(e)
        }


from ibm_watsonx_ai import Credentials
from ibm_watsonx_ai.foundation_models import ModelInference
import json
import re

import os


from dotenv import load_dotenv
load_dotenv()



IBM_API_KEY = os.getenv("IBM_API_KEY")
IBM_URL = os.getenv("IBM_URL")
IBM_PROJECT_ID = os.getenv("IBM_PROJECT_ID")





credentials = Credentials(
    url=IBM_URL,
    api_key=IBM_API_KEY
)

model = ModelInference(
    model_id="ibm/granite-4-h-small",
    credentials=credentials,
    project_id=IBM_PROJECT_ID
)

print("IBM API KEY loaded:", bool(IBM_API_KEY))
print("IBM URL loaded:", bool(IBM_URL))
print("IBM PROJECT ID loaded:", bool(IBM_PROJECT_ID))



def ask_ai(failure_type):

    prompt = f"""
You are an industrial predictive maintenance expert.

A machine learning model detected:

Failure Type: {failure_type}

Create a maintenance report.

Return ONLY valid JSON.
Do not use Markdown.
Do not add text before or after the JSON.

Use exactly this structure:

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

    response = model.generate_text(prompt=prompt)

    print("RAW AI RESPONSE:", repr(response))

    # Find the JSON object inside the AI response
    match = re.search(r'\{.*\}', response, re.DOTALL)

    if match:
        json_text = match.group(0)

        try:
            parsed_response = json.loads(json_text)

            print("JSON PARSED SUCCESSFULLY")

            return parsed_response

        except json.JSONDecodeError as e:
            print("JSON PARSE ERROR:", e)

    return {
    "title": f"Maintenance Analysis for {failure_type}",
    "why": response,
    "causes": [],
    "solutions": [],
    "prevention": [],
    "safety": [],
    "severity": "Unknown",
    "severity_reason": "The AI response could not be converted into structured format."
    }
   








    
    

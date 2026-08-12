from google import genai
from dotenv import load_dotenv
import os

# Load API Key
load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

MODEL_NAME = "gemini-flash-latest"


def generate_test_cases(feature_name, app_type, test_type, description):

    prompt = f"""
You are a Senior QA Engineer with 10+ years of experience.

Generate professional software test cases.

Feature Name:
{feature_name}

Application Type:
{app_type}

Testing Category:
{test_type}

Feature Description:
{description}

Instructions:

- Generate a structured Markdown report.
- Do NOT include To, From, Date, Subject.
- Use tables wherever appropriate.
- Keep the response professional.

Return the report in this format.

# 🧪 AI Test Case Report

## 📋 Feature Summary

Brief summary of the feature.

## ✅ Positive Test Cases

Create at least 5 positive test cases.

For each include:

- Test Case ID
- Test Scenario
- Test Steps
- Expected Result

## ❌ Negative Test Cases

Generate at least 5 negative test cases.

## ⚠ Boundary Test Cases

Generate at least 3 boundary test cases.

## 🧩 Edge Test Cases

Generate at least 3 edge cases.

## 📌 Assumptions

Mention assumptions made while generating the test cases.
"""

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    return response.text
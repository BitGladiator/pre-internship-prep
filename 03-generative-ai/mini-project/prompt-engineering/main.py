import os
import time

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing from .env")

client = genai.Client(api_key=api_key)

MODEL = "gemini-3.8-flash"

BUG_REPORTS = [
    {
        "bug": "Users cannot log in after a password reset.",
        "expected": "HIGH",
    },
    {
        "bug": "The dashboard heading has the wrong font size.",
        "expected": "LOW",
    },
    {
        "bug": "Searching for products takes 15 seconds.",
        "expected": "MEDIUM",
    },
    {
        "bug": "The application crashes when uploading a CSV file.",
        "expected": "HIGH",
    },
    {
        "bug": "The footer contains a spelling mistake.",
        "expected": "LOW",
    },
]


SYSTEM_INSTRUCTION = """
You are a software bug-triage assistant.

Classify each bug as exactly one of:
LOW, MEDIUM, HIGH.

Use these guidelines:
LOW: Cosmetic issue with little functional impact.
MEDIUM: Functionality is affected, but a workaround exists.
HIGH: A critical workflow is broken or the application crashes.

Do not invent facts.
Return a concise decision summary.
Your first line must be:
Severity: LOW, MEDIUM, or HIGH
"""


FEW_SHOT_EXAMPLES = """
Examples:

Bug: The logo is slightly misaligned.
Severity: LOW

Bug: The search feature is slow but still works.
Severity: MEDIUM

Bug: All users receive an error when trying to log in.
Severity: HIGH
"""


def build_prompt(bug, use_examples):
    if use_examples:
        examples = FEW_SHOT_EXAMPLES
    else:
        examples = ""

    return f"""
{examples}

Analyze this bug systematically.

<bug_report>
{bug}
</bug_report>

Consider the impact and provide a concise decision summary.

Return:
Severity: LOW, MEDIUM, or HIGH
Reason: One short explanation
"""


def call_gemini(prompt):
    start = time.perf_counter()

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_INSTRUCTION,
            temperature=0,
            top_p=0.95,
            max_output_tokens=150,
        ),
    )

    elapsed = time.perf_counter() - start

    return response.text, elapsed


def extract_severity(response_text):
    for line in response_text.splitlines():
        if line.strip().upper().startswith("SEVERITY:"):
            label = line.split(":", 1)[1].strip().upper()

            if label in {"LOW", "MEDIUM", "HIGH"}:
                return label

    return "UNKNOWN"


def run_experiment(use_examples):
    correct = 0
    total_time = 0

    approach = "Few-shot" if use_examples else "Zero-shot"

    print(f"\n--- {approach} Experiment ---")

    for item in BUG_REPORTS:
        prompt = build_prompt(item["bug"], use_examples)

        output, elapsed = call_gemini(prompt)

        predicted = extract_severity(output)
        expected = item["expected"]

        if predicted == expected:
            correct += 1

        total_time += elapsed

        print("\nBug:", item["bug"])
        print("Expected:", expected)
        print("Predicted:", predicted)
        print("Time:", round(elapsed, 2), "seconds")

    accuracy = (correct / len(BUG_REPORTS)) * 100

    print("\nAccuracy:", round(accuracy, 2), "%")
    print("Total time:", round(total_time, 2), "seconds")


if __name__ == "__main__":
    run_experiment(use_examples=False)
    run_experiment(use_examples=True)

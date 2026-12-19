import json
from typing import Literal

from pydantic import BaseModel, Field, ValidationError
from google.genai import types

from app.retrieval import client


MODEL = "gemini-2.5-flash"



class TicketTriage(BaseModel):
    category: Literal[
        "authentication",
        "database",
        "deployment",
        "performance",
        "other"
    ]

    priority: Literal[
        "low",
        "medium",
        "high",
        "critical"
    ]

    summary: str = Field(
        description="A short summary of the reported issue"
    )

    suggested_action: str = Field(
        description="A practical next step for investigating the issue"
    )



def analyze_ticket(bug_report):
    prompt = f"""
You are a software engineering issue triage assistant.

Analyze the following bug report.

Choose the most appropriate category and priority.
Do not invent facts that are not present in the report.
Suggest a reasonable next investigation step.

Bug report:
{bug_report}
"""

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=0.0,
            response_mime_type="application/json",
            response_schema=TicketTriage
        )
    )


    try:
        ticket = TicketTriage.model_validate_json(
            response.text
        )

        return {
            "success": True,
            "ticket": ticket.model_dump()
        }

    except ValidationError as error:
        return {
            "success": False,
            "error": str(error)
        }



if __name__ == "__main__":
    bug_report = (
        "Users cannot log in because their authentication "
        "tokens are being rejected immediately after login."
    )

    result = analyze_ticket(bug_report)

    print("\nBUG REPORT:")
    print(bug_report)

    print("\nTRIAGE RESULT:")
    print(json.dumps(result, indent=4))

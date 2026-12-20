from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from app.qa import answer_question
from app.triage import analyze_ticket


app = FastAPI(
    title="Technical Documentation Assistant",
    description="Ask technical questions and analyze bug reports.",
    version="1.0.0"
)



class QuestionRequest(BaseModel):
    question: str = Field(min_length=3)



class BugReportRequest(BaseModel):
    bug_report: str = Field(min_length=10)



@app.get("/")
def home():
    return {
        "message": "Technical Documentation Assistant API is running."
    }


@app.post("/ask")
def ask_question(request: QuestionRequest):
    try:
        result = answer_question(request.question)
        return result

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Question processing failed: {str(error)}"
        )



@app.post("/triage")
def triage_bug(request: BugReportRequest):
    try:
        result = analyze_ticket(request.bug_report)

        if not result["success"]:
            raise HTTPException(
                status_code=502,
                detail="Could not generate a valid triage result."
            )

        return result["ticket"]

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Ticket analysis failed: {str(error)}"
        )
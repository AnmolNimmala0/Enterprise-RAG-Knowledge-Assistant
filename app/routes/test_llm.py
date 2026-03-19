from fastapi import APIRouter
from app.llm.client import ask_llm

router = APIRouter()

@router.get("/test-llm")
def test_llm():

    question = "What is the company refund policy?"
    context = """
Employees must submit reimbursement forms within 30 days of travel.
"""

    response = ask_llm(question, context)

    return response
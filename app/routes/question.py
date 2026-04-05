import json
import re
from fastapi import APIRouter
from models.question_model import QuestionResponse

router = APIRouter(prefix="/question", tags=["Question"])


def extract_question_id(q):
    _id = q.get("_id")

    if isinstance(_id, dict) and "$oid" in _id:
        return _id["$oid"]

    return str(_id)


def clean_html(text):
    if not text:
        return ""
    return re.sub(r"<.*?>", "", text)


@router.get("/{question_id}", response_model=QuestionResponse)
def get_question(question_id: str):
    with open("data/question_bank.json") as f:
        data = json.load(f)

    for q in data:
        q_id = extract_question_id(q)

        if q_id == question_id:
            question_type = q.get("questionType")
            q_data = q.get(question_type) or {}

            return {
                "id": q_id,
                "type": question_type,
                "subject": q.get("subject"),
                "topic": q.get("topic"),
                "difficulty": q.get("difficulty"),
                "question": clean_html(q_data.get("question", "")),
                "answer": q_data.get("answer"),
                "solution": clean_html(q_data.get("solution", ""))
            }

    return {"error": "Question not found"}
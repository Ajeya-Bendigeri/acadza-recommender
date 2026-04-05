import json
from typing import List, Optional
from utils.parser import extract_question_id

DATA_PATH = "data/question_bank.json"


def load_questions():
    with open(DATA_PATH) as f:
        return json.load(f)


def get_question_by_id(question_id: str) -> Optional[dict]:
    questions = load_questions()

    for q in questions:
        q_id = extract_question_id(q)

        if q_id == question_id:
            return q

    return None


def get_questions_by_filter(subject=None, difficulty=None) -> List[dict]:
    questions = load_questions()

    result = []

    for q in questions:
        if subject and q.get("subject") != subject:
            continue

        if difficulty and q.get("difficulty") != difficulty:
            continue

        result.append(q)

    return result
import json
import random

from app.routes.question import clean_html


def load_questions():
    with open("data/question_bank.json") as f:
        return json.load(f)

import random

def select_questions_full(subject, chapters, difficulty=2, limit=5):
    """
    Select questions for a given subject, weak chapters, and difficulty.
    Uses case-insensitive substring match for chapter/topic to avoid empty results.
    """
    questions = load_questions() 
    filtered = []

    chapters_lower = [ch.lower() for ch in chapters]

    for q in questions:
        q_subject = q.get("subject", "").lower()
        q_topic = q.get("topic", "").lower()
        q_chapter = q.get("chapter", "").lower() if q.get("chapter") else ""

        if q_subject != subject.lower():
            continue

        if not any(ch in q_topic or ch in q_chapter for ch in chapters_lower):
            continue

        q_difficulty = q.get("difficulty")
        if q_difficulty is None:
            continue
        if abs(q_difficulty - difficulty) > 1:
            continue

        filtered.append(q)

    selected = random.sample(filtered, min(limit, len(filtered))) if filtered else []

    result = []
    for q in selected:
        q_data = q.get("scq") or q.get("mcq") or q.get("integerQuestion") or {}
        
        result.append({
            "id": q.get("_id", {}).get("$oid", str(q.get("_id"))),
            "type": q.get("questionType"),
            "subject": q.get("subject"),
            "topic": q.get("topic"),
            "difficulty": q.get("difficulty"),
            "question": clean_html(q_data.get("question", "")),
            "answer": q_data.get("answer"),
            "solution": clean_html(q_data.get("solution", ""))
        })

    return result
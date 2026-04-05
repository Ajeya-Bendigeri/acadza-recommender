from typing import List
from models.student_model import StudentSession
import json

DATA_PATH = "data/student_performance.json"


def load_all_students() -> List[dict]:
    with open(DATA_PATH) as f:
        return json.load(f)


def get_student_sessions(student_id: str) -> List[StudentSession]:
    data = load_all_students()

    sessions = []

    for student in data:
        if student.get("student_id") == student_id:
            for attempt in student.get("attempts", []):
                sessions.append(StudentSession(**attempt))

    return sessions
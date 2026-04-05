import json
from core.analyzer import analyze_sessions
from core.recommender import generate_plan
from models.student_model import StudentSession

with open("data/student_performance.json") as f:
    students = json.load(f)

for student in students:
    student_id = student["student_id"]
    raw_sessions = student.get("attempts", [])

    sessions = [StudentSession(**s) for s in raw_sessions]

    analysis = analyze_sessions(sessions)
    plan = generate_plan(analysis, sessions)

    with open(f"sample_outputs/analyze/{student_id}.json", "w") as f:
        json.dump(analysis, f, indent=4)

    with open(f"sample_outputs/recommend/{student_id}.json", "w") as f:
        json.dump({
            "analysis": analysis,
            "plan": plan
        }, f, indent=4)

print("Sample outputs generated successfully")
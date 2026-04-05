import json
from fastapi import APIRouter
from core.analyzer import analyze_sessions
from core.leaderboard_engine import calculate_score, get_strength_weakness, get_focus_area
from models.student_model import StudentSession

router = APIRouter(prefix="/leaderboard", tags=["Leaderboard"])


@router.get("/")
def get_leaderboard():
    with open("data/student_performance.json") as f:
        data = json.load(f)

    leaderboard = []

    for student in data:
        raw_sessions = student.get("attempts", [])

        sessions = [StudentSession(**s) for s in raw_sessions]

        analysis = analyze_sessions(sessions)

        score = calculate_score(analysis)

        strength, weakness = get_strength_weakness(
            analysis.get("subject_breakdown", {})
        )

        focus = get_focus_area(analysis)

        leaderboard.append({
            "student_id": student["student_id"],
            "name": student["name"],
            "score": score,
            "strength": strength,
            "weakness": weakness,
            "focus_area": focus
        })

    leaderboard = sorted(leaderboard, key=lambda x: x["score"], reverse=True)

    for i, student in enumerate(leaderboard):
        student["rank"] = i + 1

    return leaderboard
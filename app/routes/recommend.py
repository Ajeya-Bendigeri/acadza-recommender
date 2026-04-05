from fastapi import APIRouter
from core.analyzer import analyze_sessions
from core.recommender import generate_plan
from services.student_service import get_student_sessions

router = APIRouter(prefix="/recommend", tags=["Recommend"])

@router.post("/{student_id}")
def recommend(student_id: str):
    sessions = get_student_sessions(student_id)

    analysis = analyze_sessions(sessions)
    # plan = generate_plan(analysis)
    plan = generate_plan(analysis, sessions)
    return {
        "analysis": analysis,
        "plan": plan
    }
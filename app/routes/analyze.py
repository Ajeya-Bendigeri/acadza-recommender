from fastapi import APIRouter
from core.analyzer import analyze_sessions
from services.student_service import get_student_sessions, load_all_students
from models.student_model import AnalysisResponse, StudentSession

router = APIRouter(prefix="/analyze", tags=["Analyze"])

@router.post("/{student_id}", response_model=AnalysisResponse)
def analyze_student(student_id: str):
    sessions = get_student_sessions(student_id)

    result = analyze_sessions(sessions)

    return result
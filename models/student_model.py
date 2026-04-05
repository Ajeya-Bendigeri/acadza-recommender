from pydantic import BaseModel
from typing import List, Optional, Dict
from typing import Union

class QuestionTypeSplit(BaseModel):
    scq: Optional[int] = 0
    integer: Optional[int] = 0
    mcq: Optional[int] = 0


class StudentSession(BaseModel):
    attempt_id: str
    date: str
    mode: str
    exam_pattern: Optional[str]
    subject: str
    chapters: List[str]

    duration_minutes: Optional[int]
    time_taken_minutes: Optional[int]
    completed: bool

    total_questions: int
    attempted: int
    skipped: int

    question_type_split: Optional[QuestionTypeSplit]
    attempted_type_split: Optional[QuestionTypeSplit]

    marks: Optional[Union[str, int]]

    avg_time_per_question_seconds: Optional[float]

    slowest_question_id: Optional[str]
    slowest_question_time_seconds: Optional[int]

    fastest_question_id: Optional[str]
    fastest_question_time_seconds: Optional[int]


class AnalysisResponse(BaseModel):
    avg_score: float
    avg_time_per_question: float
    accuracy: float
    subject_breakdown: Dict
    weak_subjects: list
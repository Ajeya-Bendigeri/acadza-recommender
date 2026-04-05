from pydantic import BaseModel
from typing import Optional

class SCQ(BaseModel):
    question: str
    solution: Optional[str]
    answer: Optional[str]


class Question(BaseModel):
    id: str
    questionType: str
    subject: str
    topic: Optional[str]
    subtopic: Optional[str]
    difficulty: Optional[int]

    scq: Optional[SCQ]

class QuestionResponse(BaseModel):
    id: str
    type: str
    subject: str
    topic: Optional[str]
    difficulty: Optional[int]
    question: str
    answer: Optional[str]
    solution: Optional[str]
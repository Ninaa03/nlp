from pydantic import BaseModel

class QuestionRequest(BaseModel):

    category: str

    difficulty: str


class EvaluationRequest(BaseModel):

    category: str

    question: str

    user_answer: str
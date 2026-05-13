from pydantic import BaseModel
from typing import List

# ==========================================
# QUESTION RESPONSE
# ==========================================

class QuestionResponse(BaseModel):

    question: str

    options: List[str]

    correct_answer: str

    explanation: str

# ==========================================
# EVALUATION RESPONSE
# ==========================================

class EvaluationResponse(BaseModel):

    is_correct: bool

    weakness: str

    analysis: str

    grammar_tip: str

    improvement: str
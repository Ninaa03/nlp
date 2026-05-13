from fastapi import APIRouter

from models.request_models import (
    EvaluationRequest
)

from services.evaluation_service import (
    evaluate_answer_service
)

router = APIRouter()

@router.post("/evaluate-answer")

def evaluate_answer(req: EvaluationRequest):

    return evaluate_answer_service(req)
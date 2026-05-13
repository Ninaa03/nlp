from fastapi import APIRouter

from models.request_models import (
    QuestionRequest
)

from services.question_service import (
    generate_question_service
)

router = APIRouter()

@router.post("/generate-question")

def generate_question(req: QuestionRequest):

    return generate_question_service(req)
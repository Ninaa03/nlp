from fastapi import APIRouter

from services.history_service import (
    history_service
)

router = APIRouter()

@router.get("/history")

def history():

    return history_service()
from fastapi import APIRouter

from services.recommendation_service import (
    recommendation_service
)

router = APIRouter()

@router.get("/recommendation")

def recommendation():

    return recommendation_service()
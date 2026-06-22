from fastapi import APIRouter
from src.api.v1.schemas.health_schema import HealthResponse

router = APIRouter(prefix="/api/v1")

@router.get("/health", response_model=HealthResponse)
def get_health():
    return {"status" : "healthy"}

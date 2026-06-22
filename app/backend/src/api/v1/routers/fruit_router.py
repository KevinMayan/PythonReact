from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from src.api.v1.schemas.fruit_schema import FruitCreate, FruitRead, FruitResponse
from src.core.dependencies import get_db
from src.services.fruit_service import create_fruit, get_all_fruits, get_fruit_by_name
from src.models.fruit_model import Fruit
from src.mappers.fruit_mapper import FruitMapper

router = APIRouter(prefix="/api/v1")

@router.get("/fruits", response_model=list[FruitResponse])
async def get_fruits(db : AsyncSession = Depends(get_db)) -> list[FruitResponse]:
    result : Fruit = await get_all_fruits(db)
    return FruitMapper().fruits_to_fruit_response(result)

@router.get("/fruit", response_model=FruitResponse)
async def get_fruit(fruit : FruitRead = Depends(), db : AsyncSession = Depends(get_db)) -> FruitResponse:
    result = await get_fruit_by_name(db, fruit.name)
    return  FruitMapper().fruit_to_fruit_response(result)

@router.post("/fruit", response_model=FruitResponse)
async def post_fruit(fruit : FruitCreate, db : AsyncSession = Depends(get_db)) -> FruitResponse:
    result : Fruit = await create_fruit(db, fruit.name)
    return FruitMapper().fruit_to_fruit_response(result)

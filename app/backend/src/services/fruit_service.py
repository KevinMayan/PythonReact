from sqlalchemy.ext.asyncio import AsyncSession
from src.models.fruit_model import Fruit
from src.repositories.fruit_repository import FruitRepository
from src.dtos.fruit_dto import FruitDTO
from fastapi import HTTPException

async def get_all_fruits(db : AsyncSession) -> list[FruitDTO]:
    fruit_repository : FruitRepository = FruitRepository(db)
    fruits : list[Fruit] = await fruit_repository.get_all_fruits()
    if len(fruits) <= 0:
        return []
    return [FruitDTO(id=fruit.id, name=fruit.name) for fruit in fruits]

async def get_fruit_by_name(db : AsyncSession, name : str) -> FruitDTO:
    fruit_repository : FruitRepository = FruitRepository(db)
    fruit : Fruit = await fruit_repository.get_fruit_by_name(name)
    if fruit is None:
        raise HTTPException(
                status_code=404,
                detail="Fruit not found",
        )
    return FruitDTO(id=fruit.id, name=fruit.name)

async def create_fruit(db : AsyncSession, name : str) -> FruitDTO:
    fruit_repository : FruitRepository = FruitRepository(db)
    fruit_exists : Fruit = await fruit_repository.get_fruit_by_name(name)
    if fruit_exists:
        raise HTTPException(
                status_code=409,
                detail="Fruit already exists",
        )
    fruit : Fruit = await fruit_repository.create_fruit(name)
    await db.commit()
    await db.refresh(fruit)
    return FruitDTO(id=fruit.id, name=fruit.name)

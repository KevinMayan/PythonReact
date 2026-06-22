from sqlalchemy.ext.asyncio import AsyncSession
from src.models.fruit_model import Fruit
from sqlalchemy import select

class FruitRepository:
    def __init__(self, db: AsyncSession) -> None:
        self.db : AsyncSession = db
    async def create_fruit(self, name : str) -> Fruit:
        fruit : Fruit = Fruit(name=name)
        self.db.add(fruit)
        return fruit
    async def get_all_fruits(self) -> list[Fruit] | None:
        result = await self.db.scalars(select(Fruit))
        return result.all()
    async def get_fruit_by_name(self, name : str) -> Fruit | None:
        result = await self.db.scalars(select(Fruit).where(Fruit.name == name))
        return result.first()

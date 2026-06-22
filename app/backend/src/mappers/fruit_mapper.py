from src.models.fruit_model import Fruit
from src.dtos.fruit_dto import FruitDTO
from src.api.v1.schemas.fruit_schema import FruitResponse

class FruitMapper:
    @staticmethod
    def fruits_to_fruit_response(fruits : list[FruitDTO]) -> list[FruitResponse]:
        return [FruitResponse(id=fruit.id, name=fruit.name) for fruit in fruits]
    @staticmethod
    def fruit_to_fruit_response(fruit : FruitDTO) -> FruitResponse:
        return FruitResponse(id=fruit.id, name=fruit.name)

from pydantic import BaseModel, ConfigDict

class FruitCreate(BaseModel):
    name : str

class FruitRead(BaseModel):
    name : str

class FruitResponse(BaseModel):
    id : int
    name : str
    model_config = ConfigDict(from_attributes=True)

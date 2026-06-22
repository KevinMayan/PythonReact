from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column
from src.db.database import Base

class Fruit(Base):
    __tablename__ : str = "fruits"
    id : Mapped[int] = mapped_column(primary_key=True)
    name : Mapped[str] = mapped_column(String(20), unique=True)

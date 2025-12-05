import uuid

from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, UUID

from pydantic import BaseModel, ConfigDict

Base = declarative_base()


class Item(Base):
    __tablename__ = "items"
    id = Column(UUID, default=uuid.uuid4, primary_key=True)


class ItemResponse(BaseModel):
    id: uuid.UUID

    model_config = ConfigDict(from_attributes=True)

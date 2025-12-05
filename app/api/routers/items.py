import uuid
from typing import Any

from fastapi import APIRouter, HTTPException
from sqlalchemy import func, select

from app.api.deps import SessionDep
from app.api.helpers import get_or_404
from app.models import Item, ItemResponse

router = APIRouter(prefix="/items", tags=["items"])


@router.get("/", response_model=list[ItemResponse])
async def read_items(
    session: SessionDep,
    skip: int = 0,
    limit: int = 100,
) -> Any:
    """
    Retrieve items.
    """
    items = await session.execute(select(Item).offset(skip).limit(limit))
    return items.scalars().all()


@router.get("/{id}", response_model=ItemResponse)
async def read_item(
    session: SessionDep,
    id: uuid.UUID,
) -> Any:
    """
    Get item by ID.
    """
    item = await session.execute(select(Item).where(Item.id == id))
    return await get_or_404(item)

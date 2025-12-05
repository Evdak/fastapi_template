from fastapi import HTTPException
from sqlalchemy import Result


async def get_or_404(item: Result, message="Not found"):
    obj = item.scalars().first()
    if not obj:
        raise HTTPException(404, message)
    return obj

from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession


async def add_item(session: AsyncSession, model, data):
    item = model(**data.model_dump())
    session.add(item)
    await session.commit()
    await session.refresh(item)
    return item


async def get_item(session: AsyncSession, model, item_id: int):
    item = await session.get(model, item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="not found")
    return item


async def update_item(session: AsyncSession, model, item_id: int, data):
    item = await get_item(session, model, item_id)
    update_data = data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(item, key, value)
    await session.commit()
    await session.refresh(item)
    return item


async def delete_item(session: AsyncSession, model, item_id: int):
    item = await get_item(session, model, item_id)
    await session.delete(item)
    await session.commit()


async def search_items(session: AsyncSession, model, filters: dict):
    stmt = select(model)
    for field, value in filters.items():
        if value is None:
            continue
        column = getattr(model, field)
        if isinstance(value, str):
            stmt = stmt.where(column.ilike(f"%{value}%"))
        else:
            stmt = stmt.where(column == value)
    result = await session.scalars(stmt)
    return list(result.all())


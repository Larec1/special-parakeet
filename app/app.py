from fastapi import FastAPI, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from lifespan import lifespan

import models, schemas
from dependencies import get_db_session
from services import add_item, get_item, update_item, delete_item


app = FastAPI(
    title="Advertisement API",
    description="Simple advertisement service",
    version="0.0.1",
    lifespan=lifespan,
)

@app.post("/advertisement", response_model=schemas.CreateAdvertisementResponse)
async def create_advertisement(
    data: schemas.CreateAdvertisementRequest,
    session: AsyncSession = Depends(get_db_session),
):
    new_adv = await add_item(session, models.Advertisement, data)
    return schemas.CreateAdvertisementResponse(id=new_adv.id)


@app.get("/advertisement/{advertisement_id}", response_model=schemas.GetAdvertisementResponse)
async def get_advertisement(
    advertisement_id: int,
    session: AsyncSession = Depends(get_db_session),
):
    adv = await get_item(session, models.Advertisement, advertisement_id)
    return schemas.GetAdvertisementResponse(**adv.to_dict())


@app.patch("/advertisement/{advertisement_id}", response_model=schemas.UpdateAdvertisementResponse)
async def patch_advertisement(
    advertisement_id: int,
    update_data: schemas.UpdateAdvertisementRequest,
    session: AsyncSession = Depends(get_db_session),
):
    adv = await update_item(session, models.Advertisement, advertisement_id, update_data)
    return schemas.UpdateAdvertisementResponse(**adv.to_dict())


@app.delete("/advertisement/{advertisement_id}", response_model=schemas.OKResponse)
async def delete_advertisement(
    advertisement_id: int,
    session: AsyncSession = Depends(get_db_session),
):
    await delete_item(session, models.Advertisement, advertisement_id)
    return schemas.OKResponse()


@app.get("/advertisement", response_model=list[schemas.GetAdvertisementResponse])
async def search_advertisements(
    title: str | None = Query(None),
    description: str | None = Query(None),
    author: str | None = Query(None),
    price: int | None = Query(None, ge=0),
    session: AsyncSession = Depends(get_db_session),
):
    stmt = select(models.Advertisement)
    if title:
        stmt = stmt.where(models.Advertisement.title.ilike(f"%{title}%"))
    if description:
        stmt = stmt.where(models.Advertisement.description.ilike(f"%{description}%"))
    if author:
        stmt = stmt.where(models.Advertisement.author.ilike(f"%{author}%"))
    if price is not None:
        stmt = stmt.where(models.Advertisement.price == price)

    result = await session.scalars(stmt)
    items = list(result.all())
    return [schemas.GetAdvertisementResponse(**item.to_dict()) for item in items]


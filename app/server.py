from fastapi import Depends, FastAPI, HTTPException, Query
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db import Base, SessionLocal, engine, get_session
from app.models import Advertisement
from app.schemas import AdvertisementCreate, AdvertisementOut, AdvertisementUpdate


app = FastAPI(title="Advertisement API")


def get_db() -> Session:
    db = get_session()
    try:
        yield db
    finally:
        db.close()


@app.on_event("startup")
def on_startup() -> None:
    Base.metadata.create_all(bind=engine)


@app.post("/advertisement", response_model=AdvertisementOut)
def create_advertisement(payload: AdvertisementCreate, db: Session = Depends(get_db)):
    adv = Advertisement(**payload.model_dump())
    db.add(adv)
    db.commit()
    db.refresh(adv)
    return adv


@app.get("/advertisement/{advertisement_id}", response_model=AdvertisementOut)
def get_advertisement(advertisement_id: int, db: Session = Depends(get_db)):
    adv = db.get(Advertisement, advertisement_id)
    if adv is None:
        raise HTTPException(status_code=404, detail="advertisement not found")
    return adv


@app.patch("/advertisement/{advertisement_id}", response_model=AdvertisementOut)
def update_advertisement(
    advertisement_id: int,
    payload: AdvertisementUpdate,
    db: Session = Depends(get_db),
):
    adv = db.get(Advertisement, advertisement_id)
    if adv is None:
        raise HTTPException(status_code=404, detail="advertisement not found")

    data = payload.model_dump(exclude_unset=True)
    for key, value in data.items():
        setattr(adv, key, value)

    db.commit()
    db.refresh(adv)
    return adv


@app.delete("/advertisement/{advertisement_id}")
def delete_advertisement(advertisement_id: int, db: Session = Depends(get_db)):
    adv = db.get(Advertisement, advertisement_id)
    if adv is None:
        raise HTTPException(status_code=404, detail="advertisement not found")

    db.delete(adv)
    db.commit()
    return {"status": "deleted"}


@app.get("/advertisement", response_model=list[AdvertisementOut])
def search_advertisements(
    title: str | None = Query(None),
    description: str | None = Query(None),
    author: str | None = Query(None),
    price_min: int | None = Query(None, ge=0),
    price_max: int | None = Query(None, ge=0),
    db: Session = Depends(get_db),
):
    stmt = select(Advertisement)

    if title:
        stmt = stmt.where(Advertisement.title.ilike(f"%{title}%"))
    if description:
        stmt = stmt.where(Advertisement.description.ilike(f"%{description}%"))
    if author:
        stmt = stmt.where(Advertisement.author.ilike(f"%{author}%"))
    if price_min is not None:
        stmt = stmt.where(Advertisement.price >= price_min)
    if price_max is not None:
        stmt = stmt.where(Advertisement.price <= price_max)

    stmt = stmt.order_by(Advertisement.created_at.desc())
    return list(db.scalars(stmt).all())

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import Optional
from app.database import get_db
from app.models import Advertisement
from app.schemas import AdvertisementCreate, AdvertisementUpdate, AdvertisementResponse

router = APIRouter()


def validate_price_range(price_min: Optional[float], price_max: Optional[float]):
    if price_min is not None and price_max is not None and price_min > price_max:
        raise HTTPException(status_code=400, detail="price_min не может быть больше price_max")


@router.post("/advertisement", response_model=AdvertisementResponse, status_code=201)
async def create_advertisement(ad_data: AdvertisementCreate, db: AsyncSession = Depends(get_db)):
    try:
        new_ad = Advertisement(
            title=ad_data.title,
            description=ad_data.description,
            price=ad_data.price,
            author=ad_data.author
        )
        db.add(new_ad)
        await db.commit()
        await db.refresh(new_ad)
        return new_ad
    except Exception:
        await db.rollback()
        raise HTTPException(status_code=500, detail="Внутренняя ошибка сервера")


@router.get("/advertisement/{advertisement_id}", response_model=AdvertisementResponse)
async def get_advertisement(advertisement_id: str, db: AsyncSession = Depends(get_db)):
    try:
        result = await db.execute(select(Advertisement).where(Advertisement.id == advertisement_id))
        ad = result.scalar_one_or_none()
        if not ad:
            raise HTTPException(status_code=404, detail="Объявление не найдено")
        return ad
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(status_code=500, detail="Внутренняя ошибка сервера")


@router.patch("/advertisement/{advertisement_id}", response_model=AdvertisementResponse)
async def update_advertisement(advertisement_id: str, ad_data: AdvertisementUpdate, db: AsyncSession = Depends(get_db)):
    try:
        result = await db.execute(select(Advertisement).where(Advertisement.id == advertisement_id))
        ad = result.scalar_one_or_none()
        if not ad:
            raise HTTPException(status_code=404, detail="Объявление не найдено")

        update_data = ad_data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(ad, field, value)

        await db.commit()
        await db.refresh(ad)
        return ad
    except HTTPException:
        raise
    except Exception:
        await db.rollback()
        raise HTTPException(status_code=500, detail="Внутренняя ошибка сервера")


@router.delete("/advertisement/{advertisement_id}", status_code=204)
async def delete_advertisement(advertisement_id: str, db: AsyncSession = Depends(get_db)):
    try:
        result = await db.execute(select(Advertisement).where(Advertisement.id == advertisement_id))
        ad = result.scalar_one_or_none()
        if not ad:
            raise HTTPException(status_code=404, detail="Объявление не найдено")

        await db.delete(ad)
        await db.commit()
        return None
    except HTTPException:
        raise
    except Exception:
        await db.rollback()
        raise HTTPException(status_code=500, detail="Внутренняя ошибка сервера")


@router.get("/advertisement", response_model=list[AdvertisementResponse])
async def search_advertisements(
        title: Optional[str] = Query(None, min_length=1),
        description: Optional[str] = Query(None, min_length=1),
        price_min: Optional[float] = Query(None, ge=0),
        price_max: Optional[float] = Query(None, ge=0),
        author: Optional[str] = Query(None, min_length=1),
        skip: int = Query(0, ge=0),
        limit: int = Query(100, ge=1, le=100),
        db: AsyncSession = Depends(get_db)
):
    validate_price_range(price_min, price_max)
    try:
        query = select(Advertisement)

        if title:
            query = query.where(Advertisement.title.ilike(f"%{title}%"))
        if description:
            query = query.where(Advertisement.description.ilike(f"%{description}%"))
        if price_min is not None:
            query = query.where(Advertisement.price >= price_min)
        if price_max is not None:
            query = query.where(Advertisement.price <= price_max)
        if author:
            query = query.where(Advertisement.author.ilike(f"%{author}%"))

        query = query.order_by(Advertisement.created_at.desc())
        query = query.offset(skip).limit(limit)
        result = await db.execute(query)
        ads = result.scalars().all()
        return ads
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(status_code=500, detail="Внутренняя ошибка сервера")
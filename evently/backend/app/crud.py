from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from . import models, routers
from fastapi import HTTPException
from zoneinfo import ZoneInfo
from datetime import datetime

IST = ZoneInfo("Asia/Kolkata")

def _to_utc(dt: datetime):
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=IST)
    return dt.astimezone(ZoneInfo("UTC"))

async def create_event(db: AsyncSession, payload: routers.EventCreate):
    ev = models.Event(
        name=payload.name,
        location=payload.location,
        start_time=_to_utc(payload.start_time),
        end_time=_to_utc(payload.end_time),
        max_capacity=payload.max_capacity
    )
    db.add(ev)
    await db.commit()
    await db.refresh(ev)
    return ev

async def list_upcoming_events(db: AsyncSession):
    now_utc = datetime.now(ZoneInfo("UTC"))
    q = select(models.Event).where(models.Event.end_time > now_utc).order_by(models.Event.start_time)
    r = await db.execute(q)
    return r.scalars().all()

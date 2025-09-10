from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from datetime import datetime, timezone

from app.models import Event
from app.database import get_db
from app.schemas.event import EventCreate, EventResponse

router = APIRouter(prefix="/events", tags=["Events"])


# POST /events → Create a new event
@router.post("/", response_model=EventResponse)
async def create_event(event: EventCreate, db: AsyncSession = Depends(get_db)):
    # Validate: end_time > start_time
    if event.end_time <= event.start_time:
        raise HTTPException(status_code=400, detail="End time must be after start time")

    new_event = Event(
        name=event.name,
        location=event.location,
        start_time=event.start_time,
        end_time=event.end_time,
        max_capacity=event.max_capacity,
    )
    db.add(new_event)
    await db.commit()
    await db.refresh(new_event)
    return new_event


# GET /events → List all upcoming events
@router.get("/", response_model=list[EventResponse])
async def list_events(db: AsyncSession = Depends(get_db)):
    query = select(Event).where(Event.start_time >= datetime.now(timezone.utc))
    result = await db.execute(query)
    events = result.scalars().all()
    return events

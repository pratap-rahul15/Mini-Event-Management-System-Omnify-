from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from app.database import get_db
from app.models import Event, Registration
from app.schemas.registration import RegistrationCreate, RegistrationResponse

router = APIRouter(prefix="/events", tags=["Registrations"])


@router.post("/{event_id}/register", response_model=RegistrationResponse)
async def register_attendee(event_id: int, reg: RegistrationCreate, db: AsyncSession = Depends(get_db)):
    # Check if event exists
    event = await db.get(Event, event_id)
    if not event:
        raise HTTPException(status_code=404, detail="Event not found")

    # Check if capacity is full
    query = select(Registration).where(Registration.event_id == event_id)
    result = await db.execute(query)
    current_regs = result.scalars().all()

    if len(current_regs) >= event.max_capacity:
        raise HTTPException(status_code=400, detail="Event is full")

    # Check for duplicate email
    for r in current_regs:
        if r.email == reg.email:
            raise HTTPException(status_code=400, detail="You are already registered for this event")

    # Register attendee
    new_reg = Registration(
        event_id=event_id,
        name=reg.name,
        email=reg.email
    )
    db.add(new_reg)
    await db.commit()
    await db.refresh(new_reg)

    return new_reg

@router.get("/{event_id}/attendees", response_model=list[RegistrationResponse])
async def get_attendees(event_id: int, skip: int = 0, limit: int = 10, db: AsyncSession = Depends(get_db)):
    event = await db.get(Event, event_id)
    if not event:
        raise HTTPException(status_code=404, detail="Event not found")

    query = select(Registration).where(Registration.event_id == event_id).offset(skip).limit(limit)
    result = await db.execute(query)
    attendees = result.scalars().all()
    return attendees

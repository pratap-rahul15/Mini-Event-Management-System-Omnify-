from pydantic import BaseModel, EmailStr
from datetime import datetime


class EventBase(BaseModel):
    name: str
    location: str | None = None
    start_time: datetime
    end_time: datetime
    max_capacity: int


class EventCreate(EventBase):
    pass


class EventResponse(EventBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True  # tells Pydantic to read from SQLAlchemy model


class RegistrationBase(BaseModel):
    name: str
    email: EmailStr


class RegistrationCreate(RegistrationBase):
    pass


class RegistrationResponse(RegistrationBase):
    id: int
    event_id: int
    registered_at: datetime

    class Config:
        from_attributes = True

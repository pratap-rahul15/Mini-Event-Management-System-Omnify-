from pydantic import BaseModel, EmailStr
from datetime import datetime


class RegistrationCreate(BaseModel):
    name: str
    email: EmailStr


class RegistrationResponse(BaseModel):
    id: int
    event_id: int
    name: str
    email: EmailStr
    registered_at: datetime

    class Config:
        orm_mode = True

from pydantic import BaseModel, EmailStr, validator
from typing import Optional
from datetime import datetime

class EventCreate(BaseModel):
    name: str
    location: Optional[str]
    start_time: datetime
    end_time: datetime
    max_capacity: int

    @validator("max_capacity")
    def capacity_positive(cls,v):
        if v <= 0: raise ValueError("must be > 0")
        return v

class EventOut(BaseModel):
    id: int
    name: str
    location: Optional[str]
    start_time: datetime
    end_time: datetime
    max_capacity: int
    class Config:
        orm_mode = True

class RegisterIn(BaseModel):
    name: str
    email: EmailStr

class AttendeeOut(BaseModel):
    name: str
    email: EmailStr
    registered_at: datetime
    class Config:
        orm_mode = True

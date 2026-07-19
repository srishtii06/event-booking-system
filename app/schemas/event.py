from datetime import datetime

from pydantic import BaseModel, Field


class CreateEventRequest(BaseModel):
    title: str = Field(min_length=3)
    description: str
    location: str
    date: datetime
    totalTickets: int = Field(gt=0)


class UpdateEventRequest(BaseModel):
    title: str | None = None
    description: str | None = None
    location: str | None = None
    date: datetime | None = None
    totalTickets: int | None = Field(default=None, gt=0)

class EventResponse(BaseModel):
    id: str
    title: str
    description: str
    location: str
    date: datetime
    totalTickets: int
    availableTickets: int    
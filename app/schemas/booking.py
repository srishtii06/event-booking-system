from pydantic import BaseModel, Field


class BookEventRequest(BaseModel):
    quantity: int = Field(gt=0)
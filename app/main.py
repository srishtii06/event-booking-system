from fastapi import FastAPI
from app.routes.auth import router as auth_router

from app.routes.event import router as event_router



app = FastAPI(title="Event Booking API",version="1.0.0")
app.include_router(auth_router)
app.include_router(event_router)

@app.get("/")
async def root():
    return {
        "message": "Event Booking API Running"
    }
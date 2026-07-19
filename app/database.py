from motor.motor_asyncio import AsyncIOMotorClient

from app.config import settings

client = AsyncIOMotorClient(settings.MONGO_URI)

db = client[settings.DATABASE_NAME]


users_collection = db.users
events_collection = db.events
bookings_collection = db.bookings
from datetime import datetime, UTC

from bson import ObjectId
from pymongo import ReturnDocument

from app.database import (
    bookings_collection,
    events_collection,
)

from app.services.queue_service import enqueue
from app.utils.helper import serialize_document


async def book_event(
    event_id: str,
    quantity: int,
    user,
):
    event = await events_collection.find_one_and_update(
        {
            "_id": ObjectId(event_id),
            "availableTickets": {
                "$gte": quantity
            }
        },
        {
            "$inc": {
                "availableTickets": -quantity
            }
        },
        return_document=ReturnDocument.AFTER,
    )

    if not event:

        existing = await events_collection.find_one(
            {
                "_id": ObjectId(event_id)
            }
        )

        if not existing:
            raise ValueError("Event not found")

        raise ValueError("Not enough tickets available")

    booking = {
        "eventId": ObjectId(event_id),
        "customerId": user["_id"],
        "quantity": quantity,
        "status": "confirmed",
        "bookedAt": datetime.now(UTC),
    }

    result = await bookings_collection.insert_one(
        booking
    )

    booking = await bookings_collection.find_one(
        {
            "_id": result.inserted_id
        }
    )

    enqueue(
        {
            "type": "booking_confirmation",
            "bookingId": str(result.inserted_id),
            "customerEmail": user["email"],
            "eventId": event_id,
        }
    )

    return serialize_document(booking)
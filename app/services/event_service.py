from datetime import UTC, datetime, timezone
from app.utils.helper import serialize_document
from bson import ObjectId
from app.database import events_collection



async def create_event(data, organizer_id):
    event = {
        "title": data.title,
        "description": data.description,
        "location": data.location,
        "date": data.date,
        "totalTickets": data.totalTickets,
        "availableTickets": data.totalTickets,
        "organizerId": ObjectId(organizer_id),
        "createdAt": datetime.now(timezone.utc),
        "updatedAt": datetime.now(timezone.utc),
    }

    result = await events_collection.insert_one(event)

    event["_id"] = str(result.inserted_id)

    return serialize_document(event)

async def get_events():
    cursor = events_collection.find()

    events = []

    async for event in cursor:
        event = serialize_document(event)
        events.append(event)

    return events




async def get_event(event_id: str):
    event = await events_collection.find_one(
        {"_id": ObjectId(event_id)}
    )

    if not event:
        return None

    event["_id"] = str(event["_id"])
    event["organizerId"] = str(event["organizerId"])

    return event



async def update_event(event_id: str, data, user):
    event = await events_collection.find_one({
        "_id": ObjectId(event_id)
    })

    if not event:
        raise ValueError("Event not found")
    
    print(event["organizerId"])
    print(user["_id"])

    if event["organizerId"] != user["_id"]:
        raise PermissionError("You are not allowed to update this event")

    update_data = {}

    payload = data.model_dump(exclude_none=True)

    for key, value in payload.items():
        update_data[key] = value

    update_data["updatedAt"] = datetime.now(UTC)

    if update_data:
        await events_collection.update_one(
            {"_id": ObjectId(event_id)},
            {
                "$set": update_data
            }
        )

    updated = await events_collection.find_one(
        {"_id": ObjectId(event_id)}
    )

    return serialize_document(updated)
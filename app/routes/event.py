from app.utils.helper import serialize_document
from fastapi import APIRouter, Depends, HTTPException

from app.services.queue_service import enqueue

from app.auth.dependancies import (
    require_role,
)

from app.schemas.event import (
    CreateEventRequest,
    UpdateEventRequest,
)

from app.services.event_service import (
    create_event,
    get_events,
    get_event,
    update_event
)

ROLE_ORGANIZER = "organizer"
ROLE_CUSTOMER = "customer"

router = APIRouter(
    prefix="/events",
    tags=["Events"],
)

@router.post("")
async def create_new_event(
    data: CreateEventRequest,
    user=Depends(require_role(ROLE_ORGANIZER)),
):
    return await create_event(
        data,
        str(user["_id"]),
    )

@router.get("")
async def list_events():
    return await get_events()

@router.get("/{event_id}")
async def fetch_event(event_id: str):

    event = await get_event(event_id)

    if not event:
        raise HTTPException(
            status_code=404,
            detail="Event not found",
        )

    return serialize_document(event)



@router.put("/{event_id}")
async def update_existing_event(
    event_id: str,
    data: UpdateEventRequest,
    user=Depends(require_role(ROLE_ORGANIZER))
):
    try:

        event = await update_event(
            event_id,
            data,
            user
        )

        enqueue({
            "type": "event_updated",
            "eventId": event["_id"]
        })

        return event

    except ValueError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e)
        )

    except PermissionError as e:
        raise HTTPException(
            status_code=403,
            detail=str(e)
        )
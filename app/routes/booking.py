from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
)

from app.auth.dependancies import require_role

from app.schemas.booking import (
    BookEventRequest,
)

from app.services.booking_service import (
    book_event,
)

ROLE_CUSTOMER = "customer"

router = APIRouter(
    prefix="/events",
    tags=["Bookings"],
)


@router.post("/{event_id}/book")
async def book_event_route(
    event_id: str,
    data: BookEventRequest,
    user=Depends(require_role(ROLE_CUSTOMER)),
):
    try:

        return await book_event(
            event_id,
            data.quantity,
            user,
        )

    except ValueError as e:

        raise HTTPException(
            status_code=400,
            detail=str(e),
        )
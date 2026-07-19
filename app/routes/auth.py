from fastapi import APIRouter, HTTPException

from app.schemas.auth import (
    SignupRequest,
    LoginRequest,
    TokenResponse,
)

from app.services.auth_service import (
    signup,
    login,
)

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)


@router.post(
    "/signup",
    response_model=TokenResponse,
)
async def signup_user(data: SignupRequest):
    try:
        token = await signup(data)

        return {
            "access_token": token
        }

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e),
        )


@router.post(
    "/login",
    response_model=TokenResponse,
)
async def login_user(data: LoginRequest):
    try:
        token = await login(data)

        return {
            "access_token": token
        }

    except ValueError as e:
        raise HTTPException(
            status_code=401,
            detail=str(e),
        )
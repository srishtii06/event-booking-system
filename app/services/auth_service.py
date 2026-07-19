from bson import ObjectId

from app.database import users_collection
from app.utils.password import hash_password, verify_password
from app.auth.jwt import create_access_token


async def signup(data):
    existing = await users_collection.find_one(
        {"email": data.email}
    )

    if existing:
        raise ValueError("Email already registered")

    user = {
        "name": data.name,
        "email": data.email,
        "password": hash_password(data.password),
        "role": data.role
    }

    result = await users_collection.insert_one(user)

    token = create_access_token(
        str(result.inserted_id),
        data.role
    )

    return token


async def login(data):
    user = await users_collection.find_one(
        {"email": data.email}
    )

    if not user:
        raise ValueError("Invalid credentials")

    if not verify_password(
        data.password,
        user["password"]
    ):
        raise ValueError("Invalid credentials")

    return create_access_token(
        str(user["_id"]),
        user["role"]
    )
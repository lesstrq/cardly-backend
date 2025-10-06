from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.schemas.auth import UserAuth, UserRegister, UserResponse
from app.db.database import get_async_session
from app.db.models import User

from passlib.hash import pbkdf2_sha256


auth_router = APIRouter(prefix="/auth")


@auth_router.post("/register", response_model=UserResponse)
async def register(
    fields: UserRegister, session: AsyncSession = Depends(get_async_session)
):
    new_user = User(
        email=fields.email,
        username=fields.username,
        password_hash=pbkdf2_sha256.hash(fields.password).encode("utf-8"),
        is_admin=False,
        status_id=1,
    )

    session.add(new_user)
    await session.commit()
    await session.refresh(new_user)

    return {
        "id": new_user.id,
        "username": new_user.username,
        "email": new_user.email,
        "signup_date": new_user.signup_date,
        "email_verified_at": new_user.email_verified_at,
        "is_admin": new_user.is_admin,
        "avatar_filename": new_user.avatar_filename,
        "status_id": new_user.status_id,
    }


@auth_router.post("/login")
async def login(fields: UserAuth, session: AsyncSession = Depends(get_async_session)):
    result = await session.execute(select(User).where(User.email == fields.email))
    user = result.first()[0]
    if pbkdf2_sha256.verify(fields.password, user.password_hash):
        return {"status": "OK"}
    return {"status": "Invalid credentials"}

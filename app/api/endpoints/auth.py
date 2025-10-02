from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.schemas.auth import UserAuth, UserRegister
from app.db.database import get_async_session
from app.db.models import User

auth_router = APIRouter(
    prefix="/auth"
)

@auth_router.post("/register")
async def register(fields: UserRegister, session: AsyncSession = Depends(get_async_session)):

    new_user = User(
        email=fields.email,
        username=fields.username,
        password_hash=fields.password.encode("utf-8"),
        is_admin=False,
        status_id=1
    )

    session.add(new_user)
    await session.commit()

    return new_user
from fastapi import APIRouter, Depends, Form, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.auth.schemas import UserAuth, UserRegister, UserResponse, TokenInfo
from app.db.database import get_async_session
from app.db.models import User

import app.api.auth.utils as auth_utils
import app.db.utils as db_utils

from app.mailing.mailing import send_verification_email
from app.mailing.mailing import confirm_verification_token


auth_router = APIRouter(prefix="/auth")


@auth_router.post("/test", response_model=UserResponse)
async def test(
    credential: str = Form(), session: AsyncSession = Depends(get_async_session)
):
    user = await db_utils.get_user_by_username(username=credential, session=session)
    return UserResponse(
        id=user.id,
        email=user.email,
        username=user.username,
        signup_date=user.signup_date,
        is_admin=user.is_admin,
        status_id=user.status_id,
    )


@auth_router.post("/register", response_model=UserResponse)
async def register(
    fields: UserRegister, session: AsyncSession = Depends(get_async_session)
):
    new_user = User(
        email=fields.email,
        username=fields.username,
        password_hash=auth_utils.hash_password(fields.password),
        is_admin=False,
        status_id=1,
    )

    session.add(new_user)
    await session.commit()
    await session.refresh(new_user)

    await send_verification_email(fields.email)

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


async def validate_auth_user(
    credential: str = Form(),
    password: str = Form(),
    session: AsyncSession = Depends(get_async_session),
):
    unauhorized_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED, detail="invalid username or password"
    )
    if not (user := await db_utils.get_user(credential, session)):
        raise unauhorized_exception
    if auth_utils.validate_password(password, user.password_hash):
        return user
    raise unauhorized_exception


@auth_router.post("/login")
async def login(user: User = Depends(validate_auth_user), response_model=TokenInfo):
    jwt_payload = {"sub": str(user.id), "username": user.username, "email": user.email}
    access_token = auth_utils.encode_jwt(payload=jwt_payload)
    return TokenInfo(access_token=access_token, token_type="Bearer")


@auth_router.post("/refresh")
async def refresh(user: User = Depends(auth_utils.get_current_token_payload)):
    pass

@auth_router.get("/verify-email")
async def verify_email(token: str, session: AsyncSession = Depends(get_async_session)):
    email = confirm_verification_token(token)
    if email:
        await db_utils.user_verified_email(email, session)
        return {"result": "OK"}
    else:
        raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED, detail="Something went wrong"
    )
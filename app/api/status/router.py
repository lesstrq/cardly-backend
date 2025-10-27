from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select, insert, delete
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.database import get_async_session
from app.api.auth.utils import get_current_auth_user, get_current_auth_user_admin
from app.api.users.schemas import UserSchema
from app.api.status.schemas import StatusSchema
from app.db.models import Status

status_router = APIRouter(prefix="/statuses")

@status_router.get("/status", response_model=StatusSchema)
async def get_status(status_id: int, user: UserSchema = Depends(get_current_auth_user), session: AsyncSession = Depends(get_async_session)):
    result = await session.execute(select(Status).where(Status.id == status_id))
    status_from_db: Status = result.first()
    if not status_from_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="status not found"
        )
    status_from_db = status_from_db[0]
    return {"id": status_from_db.id,
            "status_name": status_from_db.status_name}

@status_router.post("/status", response_model=StatusSchema)
async def create_status(status_name: str, user: UserSchema = Depends(get_current_auth_user_admin), session: AsyncSession = Depends(get_async_session)):
    new_status = Status(status_name=status_name)
    session.add(new_status)
    await session.commit()
    await session.refresh(new_status)
    return {"id": new_status.id,
            "status_name": new_status.status_name}

@status_router.patch("/status", response_model=StatusSchema)
async def update_status(fields: StatusSchema, user: UserSchema = Depends(get_current_auth_user_admin), session: AsyncSession = Depends(get_async_session)):
    result = await session.execute(select(Status).where(Status.id == fields.id))
    status_from_db: Status = result.first()
    if status_from_db:
        status_from_db = status_from_db[0]
        status_from_db.status_name = fields.status_name
        await session.commit()
        await session.refresh(status_from_db)
        return {"id": status_from_db.id,
                "status_name": status_from_db.status_name}
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="status not found"
    )
    
@status_router.delete("/status", response_model=StatusSchema)
async def delete_status(status_id: int, user: UserSchema = Depends(get_current_auth_user_admin), session: AsyncSession = Depends(get_async_session)):
    result = await session.execute(select(Status).where(Status.id == status_id))
    status_from_db: Status = result.first()
    if status_from_db:
        status_from_db = status_from_db[0]
        await session.execute(delete(Status).where(Status.id == status_id))
        await session.commit()
        return {"id": status_from_db.id,
                "status_name": status_from_db.status_name}
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="status not found"
    )
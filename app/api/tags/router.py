from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select, insert, delete
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.database import get_async_session
from app.api.auth.utils import get_current_auth_user, get_current_auth_user_admin
from app.api.users.schemas import UserSchema
from app.api.tags.schemas import TagSchema
from app.db.models import Tag

tags_router = APIRouter(prefix="/tags")

@tags_router.get("/tag", response_model=TagSchema)
async def get_tag(tag_id: int, user: UserSchema = Depends(get_current_auth_user), session: AsyncSession = Depends(get_async_session)):
    result = await session.execute(select(Tag).where(Tag.id == tag_id))
    tag: Tag = result.first()
    if not tag:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="tag not found"
        )
    tag = tag[0]
    return {"id": tag.id,
            "name": tag.name}

@tags_router.post("/tag", response_model=TagSchema)
async def create_tag(tag_name: str, user: UserSchema = Depends(get_current_auth_user_admin), session: AsyncSession = Depends(get_async_session)):
    new_tag = Tag(name=tag_name)
    session.add(new_tag)
    await session.commit()
    await session.refresh(new_tag)
    return {"id": new_tag.id,
            "name": new_tag.name}

@tags_router.patch("/tag", response_model=TagSchema)
async def update_tag(fields: TagSchema, user: UserSchema = Depends(get_current_auth_user_admin), session: AsyncSession = Depends(get_async_session)):
    result = await session.execute(select(Tag).where(Tag.id == fields.id))
    tag: Tag = result.first()
    if tag:
        tag = tag[0]
        tag.name = fields.name
        await session.commit()
        await session.refresh(tag)
        return {"id": tag.id,
                "name": tag.name}
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="tag not found"
    )
    
@tags_router.delete("/tag", response_model=TagSchema)
async def delete_tag(tag_id: int, user: UserSchema = Depends(get_current_auth_user_admin), session: AsyncSession = Depends(get_async_session)):
    result = await session.execute(select(Tag).where(Tag.id == tag_id))
    tag: Tag = result.first()
    if tag:
        tag = tag[0]
        await session.execute(delete(Tag).where(Tag.id == tag_id))
        await session.commit()
        return {"id": tag.id,
                "name": tag.name}
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="tag not found"
    )
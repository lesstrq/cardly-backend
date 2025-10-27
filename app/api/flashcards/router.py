from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, delete

from app.api.flashcards.schemas import FlashcardCreation, FlashcardResponse
from app.db.database import get_async_session
from app.db.models import Flashcard

flashcards_router = APIRouter(prefix="/flashcards")


@flashcards_router.get("/flashcard")
async def get_flashcard(
    flashcard_id: int, session: AsyncSession = Depends(get_async_session)
):
    result = await session.execute(
        select(Flashcard).where(Flashcard.id == flashcard_id)
    )
    flashcard = result.first()
    if flashcard:
        flashcard = flashcard[0]
        return {
            "id": flashcard.id,
            "front_text": flashcard.front_text,
            "back_text": flashcard.back_text,
            "created_at": flashcard.created_at,
            "deck_id": flashcard.deck_id,
        }
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="flashcard not found"
    )


@flashcards_router.post("/flashcard", response_model=FlashcardResponse)
async def create_flashcard(
    fields: FlashcardCreation, session: AsyncSession = Depends(get_async_session)
):
    new_card = Flashcard(
        front_text=fields.front_text, back_text=fields.back_text, deck_id=fields.deck_id
    )

    session.add(new_card)
    await session.commit()
    await session.refresh(new_card)

    return {
        "id": new_card.id,
        "front_text": new_card.front_text,
        "back_text": new_card.back_text,
        "created_at": new_card.created_at,
        "deck_id": new_card.deck_id,
    }


@flashcards_router.delete("/flashcard")
async def delete_flashcard(
    flashcard_id: int, session: AsyncSession = Depends(get_async_session)
):
    result = await session.execute(
        select(Flashcard).where(Flashcard.id == flashcard_id)
    )
    flashcard = result.first()
    if flashcard:
        flashcard = flashcard[0]
        await session.delete(flashcard)
        await session.execute(delete(Flashcard).where(Flashcard.id == flashcard_id))
        await session.commit()
        return {
            "id": flashcard.id,
            "front_text": flashcard.front_text,
            "back_text": flashcard.back_text,
            "created_at": flashcard.created_at,
            "deck_id": flashcard.deck_id,
        }
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="status not found"
    )
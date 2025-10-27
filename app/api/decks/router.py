from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.api.decks.schemas import DeckCreation, DeckResponse, DeckUpdate
from app.api.flashcards.schemas import FlashcardResponse
from app.db.database import get_async_session
from app.db.models import Deck, Flashcard
from app.api.auth.utils import get_current_auth_user
from app.api.users.schemas import UserSchema
from typing import List

decks_router = APIRouter(prefix="/decks")


def generate_flashcards_list(flashcards: List[Flashcard]):
    res_flashcards = []
    for flashcard in flashcards:
        new_card = {}
        new_card["id"] = flashcard.id
        new_card["front_text"] = flashcard.front_text
        new_card["back_text"] = flashcard.back_text
        new_card["created_at"] = flashcard.created_at
        new_card["deck_id"] = flashcard.deck_id
        res_flashcards.append(new_card)
    return res_flashcards


@decks_router.post("/deck", response_model=DeckResponse)
async def create_deck(
    fields: DeckCreation,
    session: AsyncSession = Depends(get_async_session),
    user: UserSchema = Depends(get_current_auth_user),
):
    new_deck = Deck(
        title=fields.title,
        description=fields.description,
        is_public=fields.is_public,
        owner_id=user.id,
    )

    session.add(new_deck)
    await session.commit()
    await session.refresh(new_deck)

    return {
        "id": new_deck.id,
        "title": new_deck.title,
        "description": new_deck.description,
        "is_public": new_deck.is_public,
        "created_at": new_deck.created_at,
        "owner_id": new_deck.owner_id,
    }


@decks_router.get("/deck", response_model=DeckResponse)
async def get_deck(
    deck_id: int,
    session: AsyncSession = Depends(get_async_session),
    user: UserSchema = Depends(get_current_auth_user),
):
    result = await session.execute(select(Deck).where(Deck.id == deck_id))
    deck: Deck = result.first()[0]
    if not deck or (not deck.is_public and user.id != deck.owner_id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You don't have rights to perform this action",
        )
    return {
        "id": deck.id,
        "title": deck.title,
        "description": deck.description,
        "is_public": deck.is_public,
        "created_at": deck.created_at,
        "owner_id": deck.owner_id,
        "flashcards": generate_flashcards_list(deck.flashcards),
    }


@decks_router.patch("/deck")
async def update_deck(
    fields: DeckUpdate, session: AsyncSession = Depends(get_async_session)
):
    pass


@decks_router.delete("/deck")
async def delete_deck(
    deck_id: int,
    session: AsyncSession = Depends(get_async_session),
    user: UserSchema = Depends(get_current_auth_user),
):
    result = await session.execute(select(Deck).where(Deck.id == deck_id))
    deck = result.first()[0]
    if not deck.owner_id == user.id:
        print("HERE")
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You don't have rights to perform this action",
        )
    # result = await session.execute(select(Flashcard).where(Flashcard.deck_id == deck_id))
    # flashcards = result.all()
    await session.delete(deck)
    # await session.delete(flashcards)
    await session.commit()
    return {
        "id": deck.id,
        "title": deck.title,
        "description": deck.description,
        "is_public": deck.is_public,
        "created_at": deck.created_at,
        "owner_id": deck.owner_id,
        "flashcards": generate_flashcards_list(deck.flashcards),
    }

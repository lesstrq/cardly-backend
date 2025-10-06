from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.api.schemas.decks import DeckCreation, DeckResponse, DeckUpdate
from app.api.schemas.flashcards import FlashcardResponse
from app.db.database import get_async_session
from app.db.models import Deck, Flashcard

decks_router = APIRouter(prefix="/decks")


def generate_flashcards_list(flashcards):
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
    fields: DeckCreation, session: AsyncSession = Depends(get_async_session)
):
    new_deck = Deck(
        title=fields.title,
        description=fields.description,
        is_public=fields.is_public,
        owner_id=fields.owner_id,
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
async def get_deck(deck_id: int, session: AsyncSession = Depends(get_async_session)):
    result = await session.execute(select(Deck).where(Deck.id == deck_id))
    deck = result.first()[0]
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
async def delete_deck(deck_id: int, session: AsyncSession = Depends(get_async_session)):
    result = await session.execute(select(Deck).where(Deck.id == deck_id))
    deck = result.first()[0]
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

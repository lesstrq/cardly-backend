from pydantic import BaseModel, model_validator
from typing_extensions import Self
import datetime
from typing import List
from app.api.schemas.flashcards import FlashcardResponse


class DeckCreation(BaseModel):
    title: str
    description: str | None = None
    is_public: bool
    owner_id: int


class DeckResponse(BaseModel):
    id: int
    title: str
    description: str | None = None
    is_public: bool
    created_at: datetime.datetime
    owner_id: int
    # users: List[int] | None = None
    flashcards: List[FlashcardResponse] | None = None
    # tags: List[int] | None = None


class DeckUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    is_public: bool | None = None

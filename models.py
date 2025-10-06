from pydantic import BaseModel, model_validator
from datetime import datetime
from typing_extensions import Self


class FlashcardResponse(BaseModel):
    id: int
    front_text: int
    back_text: int
    created_at: datetime
    deck_id: int


class DeckResponse(BaseModel):
    id: int
    title: str
    description: str
    is_public: bool
    created_at: datetime
    owner_id: int
    flashcards: list[FlashcardResponse] = []


class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    signup_date: datetime
    email_verified_at: datetime
    avatar_path: str
    status: str
    decks: list[int] = []


class User(BaseModel):
    id: int | None = None
    username: str | None = None
    email: str | None = None


class UserAuth(BaseModel):
    username: str | None = None
    email: str | None = None
    password: str

    @model_validator(mode="after")
    def validate(self) -> Self:
        if not (self.username or self.email):
            raise ValueError("Either username or email should be specified")
        return self


class UserRegister(BaseModel):
    username: str
    email: str
    password: str
    password_repeat: str

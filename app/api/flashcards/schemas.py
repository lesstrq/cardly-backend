from pydantic import BaseModel, model_validator
from typing_extensions import Self
import datetime


class FlashcardCreation(BaseModel):
    front_text: str
    back_text: str
    deck_id: int


class FlashcardResponse(BaseModel):
    id: int
    front_text: str
    back_text: str
    created_at: datetime.datetime
    deck_id: int

from fastapi import FastAPI
from app.api.endpoints.auth import auth_router
from app.api.endpoints.decks import decks_router
from app.api.endpoints.flashcards import flashcards_router


app = FastAPI()

app.include_router(auth_router)
app.include_router(decks_router)
app.include_router(flashcards_router)

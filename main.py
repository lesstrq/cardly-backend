from fastapi import FastAPI
from app.api.auth.router import auth_router
from app.api.decks.router import decks_router
from app.api.flashcards.router import flashcards_router
from app.api.users.router import users_router
from app.api.status.router import status_router
from app.api.tags.router import tags_router

app = FastAPI()

app.include_router(auth_router)
app.include_router(decks_router)
app.include_router(flashcards_router)
app.include_router(users_router)
app.include_router(status_router)
app.include_router(tags_router)

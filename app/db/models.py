from sqlalchemy import (
    Integer,
    String,
    Column,
    ForeignKey,
    DateTime,
    LargeBinary,
    Boolean,
)
from sqlalchemy.orm import relationship, Mapped, mapped_column
from sqlalchemy.sql import func
import datetime
from typing import List
from app.db.database import Base


class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    # id = Column(Integer, primary_key=True)
    email: Mapped[str] = mapped_column(String, nullable=False, unique=True)
    # email = Column(String, nullable=False, unique=True)
    username: Mapped[str] = mapped_column(String, nullable=False, unique=True)
    # username = Column(String, nullable=False, unique=True)
    signup_date: Mapped[datetime.datetime] = mapped_column(
        DateTime, nullable=False, server_default=func.now()
    )
    # signup_date = Column(DateTime, nullable=False, server_default=func.now())
    email_verified_at: Mapped[datetime.datetime] = mapped_column(
        DateTime, nullable=True
    )
    # email_verified_at = Column(DateTime)
    password_hash: Mapped[bytes] = mapped_column(LargeBinary, nullable=False)
    # password_hash = Column(LargeBinary, nullable=False)
    is_admin: Mapped[bool] = mapped_column(Boolean, nullable=False)
    # is_admin = Column(Boolean, nullable=False)
    avatar_filename: Mapped[str] = mapped_column(String, nullable=True)
    # avatar_filename = Column(String)
    status_id: Mapped[int] = mapped_column(Integer, ForeignKey("status.id"))
    # status_id = Column(Integer, ForeignKey('status.id'))
    status: Mapped[List["Status"]] = relationship("Status", back_populates="users")
    # status = relationship('Status', back_populates='users')
    decks: Mapped[List["Deck"]] = relationship(
        "Deck", secondary="user_to_deck", back_populates="users"
    )
    # decks = relationship('Deck', secondary='user_to_deck', back_populates='users')


class Deck(Base):
    __tablename__ = "decks"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    # id = Column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String, nullable=False)
    # title = Column(String, nullable=False)
    description: Mapped[str] = mapped_column(String, nullable=True)
    # description = Column(String)
    is_public: Mapped[bool] = mapped_column(Boolean, nullable=False)
    # is_public = Column(Boolean, nullable=False)
    created_at: Mapped[datetime.datetime] = mapped_column(
        DateTime, nullable=False, server_default=func.now()
    )
    # created_at = Column(DateTime, nullable=False, server_default=func.now())
    owner_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"))
    # owner_id = Column(Integer, ForeignKey('users.id'))
    users: Mapped[List[User]] = relationship(
        "User", secondary="user_to_deck", back_populates="decks", lazy="selectin"
    )
    # users = relationship('User', secondary='user_to_deck', back_populates='decks')
    flashcards: Mapped[List["Flashcard"]] = relationship(
        "Flashcard", back_populates="deck", lazy="selectin", cascade="all"
    )
    # flashcards = relationship('Flashcard', back_populates='deck')
    tags: Mapped[List["Tag"]] = relationship(
        "Tag", secondary="deck_to_tags", back_populates="decks", lazy="selectin"
    )
    # tags = relationship('Tag', secondary='deck_to_tags', back_populates='decks')


class Flashcard(Base):
    __tablename__ = "flashcards"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    # id = Column(Integer, primary_key=True)
    front_text: Mapped[str] = mapped_column(String, nullable=False)
    # front_text = Column(String, nullable=False)
    back_text: Mapped[str] = mapped_column(String, nullable=False)
    # back_text = Column(String, nullable=False)
    created_at: Mapped[datetime.datetime] = mapped_column(
        DateTime, nullable=False, server_default=func.now()
    )
    # created_at = Column(DateTime, nullable=False, server_default=func.now())
    deck_id: Mapped[int] = mapped_column(Integer, ForeignKey("decks.id"))
    # deck_id = Column(Integer, ForeignKey('decks.id'))
    deck: Mapped[Deck] = relationship(
        "Deck", back_populates="flashcards", lazy="selectin"
    )
    # deck = relationship('Deck', back_populates='flashcards')


class Status(Base):
    __tablename__ = "status"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    # id = Column(Integer, primary_key=True)
    status_name: Mapped[str] = mapped_column(String, nullable=False)
    # status_name = Column(String, nullable=False)
    users: Mapped[List[User]] = relationship("User", back_populates="status", lazy="selectin")
    # users = relationship("User", back_populates="status")


class Tag(Base):
    __tablename__ = "tags"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    # id = Column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String, nullable=False)
    # name = Column(String, nullable=False)
    decks: Mapped[List[Deck]] = relationship("Deck", secondary="deck_to_tags", back_populates="tags", lazy="selectin")
    # decks = relationship("Deck", secondary="deck_to_tags", back_populates="tags")


class UserDeck(Base):
    __tablename__ = "user_to_deck"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    deck_id = Column(Integer, ForeignKey("decks.id"))


class DeckTag(Base):
    __tablename__ = "deck_to_tags"
    id = Column(Integer, primary_key=True)
    deck_id = Column(Integer, ForeignKey("decks.id"))
    tag_id = Column(Integer, ForeignKey("tags.id"))

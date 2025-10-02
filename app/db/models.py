from sqlalchemy import Integer, String, Column, ForeignKey, DateTime, LargeBinary, Boolean
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.db.database import Base

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    email = Column(String, nullable=False, unique=True)
    username = Column(String, nullable=False, unique=True)
    signup_date = Column(DateTime, nullable=False, server_default=func.now())
    email_verified_at = Column(DateTime)
    password_hash = Column(LargeBinary, nullable=False)
    is_admin = Column(Boolean, nullable=False)
    avatar_filename = Column(String)
    status_id = Column(Integer, ForeignKey('status.id'))
    status = relationship('Status', back_populates='users')
    decks = relationship('Deck', secondary='user_to_deck', back_populates='users')
    

class Deck(Base):
    __tablename__ = 'decks'
    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    description = Column(String)
    is_public = Column(Boolean, nullable=False)
    created_at = Column(DateTime, nullable=False, server_default=func.now())
    owner_id = Column(Integer, ForeignKey('users.id'))
    users = relationship('User', secondary='user_to_deck', back_populates='decks')
    flashcards = relationship('Flashcard', back_populates='deck')
    tags = relationship('Tag', secondary='deck_to_tags', back_populates='decks')


class Flashcard(Base):
    __tablename__ = 'flashcards'
    id = Column(Integer, primary_key=True)
    front_text = Column(String, nullable=False)
    back_text = Column(String, nullable=False)
    created_at = Column(DateTime, nullable=False, server_default=func.now())
    deck_id = Column(Integer, ForeignKey('decks.id'))
    deck = relationship('Deck', back_populates='flashcards')

class Status(Base):
    __tablename__ = 'status'
    id = Column(Integer, primary_key=True)
    status_name = Column(String, nullable=False)
    users = relationship('User', back_populates='status')


class Tag(Base):
    __tablename__ = 'tags'
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    decks = relationship('Deck', secondary='deck_to_tags', back_populates='tags')


class UserDeck(Base):
    __tablename__ = 'user_to_deck'
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'))
    deck_id = Column(Integer, ForeignKey('decks.id'))


class DeckTag(Base):
    __tablename__ = 'deck_to_tags'
    id = Column(Integer, primary_key=True)
    deck_id = Column(Integer, ForeignKey('decks.id'))
    tag_id = Column(Integer, ForeignKey('tags.id'))

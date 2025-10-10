from pydantic import BaseModel, model_validator
from typing_extensions import Self
import datetime


class TokenInfo(BaseModel):
    access_token: str
    token_type: str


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


class UserResponse(BaseModel):
    id: int
    email: str
    username: str
    signup_date: datetime.datetime
    email_verified_at: datetime.datetime | None = None
    is_admin: bool
    avatar_filename: str | None = None
    status_id: int

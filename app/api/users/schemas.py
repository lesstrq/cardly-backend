from pydantic import BaseModel
import datetime


class UserSchema(BaseModel):
    id: int
    email: str
    username: str
    signup_date: datetime.datetime
    email_verified_at: datetime.datetime | None = None
    is_admin: bool
    avatar_filename: str | None = None
    status_id: int

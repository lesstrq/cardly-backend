from pydantic import BaseModel, model_validator
from typing_extensions import Self

class UserAuth(BaseModel):
    username: str | None = None
    email: str | None = None
    password: str

    @model_validator(mode='after')
    def validate(self) -> Self:
        if not (self.username or self.email):
            raise ValueError("Either username or email should be specified")
        return self 
    
class UserRegister(BaseModel):
    username: str
    email: str
    password: str
    password_repeat: str
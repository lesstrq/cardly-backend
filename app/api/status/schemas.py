from pydantic import BaseModel

class StatusSchema(BaseModel):
    id: int
    status_name: str
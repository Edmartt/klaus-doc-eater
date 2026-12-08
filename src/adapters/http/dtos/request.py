from pydantic import BaseModel, Field


class ClientBodyRequest(BaseModel):
    content: str = Field(min_length=2)

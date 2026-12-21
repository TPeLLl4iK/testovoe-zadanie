from pydantic import BaseModel, Field


class ClientsRequest(BaseModel):
    name: str = Field(min_length=1)
    phone: str = Field(pattern=r"^\+7\d{10}$")


class ClientsResponse(ClientsRequest):
    id: int

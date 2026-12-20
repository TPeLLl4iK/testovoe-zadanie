from pydantic import BaseModel


class ClientsRequest(BaseModel):
    name: str
    phone: str


class ClientsResponse(ClientsRequest):
    id: int

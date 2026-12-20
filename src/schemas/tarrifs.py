from pydantic import BaseModel

class TarrifsRequest(BaseModel):
    id: int
    name: str
    lessons_count: int | None
    duration: int
    price: int
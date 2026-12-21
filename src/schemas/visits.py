from pydantic import BaseModel

from datetime import date, time

class VisitsRequest(BaseModel):
    client_id: int
    date: date
    time: time

class VisitsResponse(VisitsRequest):
    id: int
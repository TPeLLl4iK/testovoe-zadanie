from datetime import date

from pydantic import BaseModel


class MembershipsAdd(BaseModel):
    client_id: int
    plan_id: int
    remaining_lessons: int | None
    membership_start: date
    membership_end: date


class MembershipsRead(MembershipsAdd):
    id: int
    is_membership_active: bool

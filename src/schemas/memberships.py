from datetime import date

from pydantic import BaseModel


class MembershipAdd(BaseModel):
    client_id: int
    tariff_id: int
    remaining_lessons: int | None
    membership_start: date
    membership_end: date


class MembershipRead(MembershipAdd):
    id: int
    is_membership_active: bool

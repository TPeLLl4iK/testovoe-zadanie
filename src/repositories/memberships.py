from datetime import date

from sqlalchemy import or_, select, update

from src.models.memberships import MembershipsORM
from src.repositories.base import BaseRepository
from src.schemas.memberships import MembershipsRead


class MembershipsRepository(BaseRepository):
    model = MembershipsORM
    schema = MembershipsRead

    def get_latest(self, client_id: int):
        query = (
            select(self.model)
            .where(self.model.client_id == client_id)
            .order_by(self.model.id.desc())
            .limit(1)
        )
        result = self.session.execute(query)
        membership = result.scalar_one_or_none()
        if membership is None:
            return None
        return self.schema.model_validate(membership, from_attributes=True)


    def decrease_remaining_lessons(self, membership_id: int):
        query = (
            update(self.model)
            .where(
                self.model.id == membership_id,
                self.model.remaining_lessons > 0,
            )
            .values(
                remaining_lessons=self.model.remaining_lessons - 1,
                is_membership_active=self.model.remaining_lessons > 1,
            )
            .returning(self.model.remaining_lessons)
        )
        return self.session.execute(query).scalar_one_or_none()

    def deactivate_membership(self, membership_id: int):
        query = (
            update(self.model)
            .where(
                self.model.id == membership_id,
            )
            .values(
                is_membership_active=False
            )
        )

        self.session.execute(query)

        
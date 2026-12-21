from sqlalchemy import select

from src.repositories.base import BaseRepository
from src.models.visits import VisitsORM
from src.schemas.visits import VisitsResponse

class VisitsRepository(BaseRepository):
    model = VisitsORM
    schema = VisitsResponse

    def get_history(self, client_id: int):
        query = (
            select(self.model)
            .where(self.model.client_id == client_id)
            .order_by(
                self.model.date.desc(),
                self.model.time.desc(),
                self.model.id.desc()
            )
        )

        result = self.session.execute(query)

        return [self.schema.model_validate(visit, from_attributes=True) for visit in result.scalars().all()]
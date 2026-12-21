from datetime import datetime

from src.services.base import BaseService
from src.schemas.visits import VisitsRequest

class VisitsService(BaseService):
    def create_visit(self, client_id):
        current_datetime = datetime.now()
        

        visit_data = VisitsRequest(
            client_id=client_id,
            date=current_datetime.date(),
            time=current_datetime.time().replace(microsecond=0),
        )

        self.db.visits.create(visit_data)

    def get_visits(self, client_id):
        return self.db.visits.get_history(client_id)
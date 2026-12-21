from src.exceptions import ObjectNotFoundError, TariffNotFoundError
from src.services.base import BaseService


class TarrifsService(BaseService):
    def get_tariffs(self):
        return self.db.tariffs.get_all()

    def get_one_tariff(self, plan_id: int):
        try:
            return self.db.tariffs.get_one(id=plan_id)
        
        except ObjectNotFoundError:
            raise TariffNotFoundError

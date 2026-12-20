from src.exceptions import ObjectNotFoundError, TariffNotFoundError
from src.services.base import BaseService


class TarrifsService(BaseService):
    def get_tariffs(self):
        return self.db.tariffs.get_all()

    def get_one_tariff(self, tariff_id: int):
        try:
            return self.db.tariffs.get_one(id=tariff_id)
        
        except ObjectNotFoundError:
            raise TariffNotFoundError

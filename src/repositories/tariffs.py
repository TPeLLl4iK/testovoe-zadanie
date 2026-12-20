from src.repositories.base import BaseRepository
from src.models.tariffs import TarrifsORM
from src.schemas.tarrifs import TarrifsRequest


class TarrifsRepository(BaseRepository):
    model = TarrifsORM
    schema = TarrifsRequest
from sqlalchemy import select

from src.models.clients import ClientsORM
from src.repositories.base import BaseRepository
from src.schemas.clients import ClientsResponse


class ClientsRepository(BaseRepository):
    model = ClientsORM
    schema = ClientsResponse
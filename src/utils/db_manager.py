from src.repositories.tariffs import TarrifsRepository
from src.repositories.clients import ClientsRepository
from src.repositories.memberships import MembershipsRepository
from src.repositories.visits import VisitsRepository


class DBManager:
    def __init__(self, session_factory):
        self.session_factory = session_factory


    def __enter__(self):
        self.session = self.session_factory()

        self.tariffs = TarrifsRepository(self.session)
        self.clients = ClientsRepository(self.session)
        self.memberships = MembershipsRepository(self.session)
        self.visits = VisitsRepository(self.session)

        return self

    def __exit__(self, *args):
        self.session.rollback()
        self.session.close()

    def commit(self):
        self.session.commit()


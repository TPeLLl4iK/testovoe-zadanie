from datetime import date

from src.exceptions import ClientNotFoundError, ObjectNotFoundError
from src.schemas.clients import ClientsRequest
from src.services.base import BaseService


class ClientsService(BaseService):
    def get_client(self, **filters):
        try:
            return self.db.clients.get_one(**filters)
        except ObjectNotFoundError:
            raise ClientNotFoundError

    def get_client_with_membership(self, **filters):
        client = self.get_client(**filters)
        membership = self.db.memberships.get_latest(client.id)
        if membership is not None:
            if not membership.is_membership_active or membership.membership_end < date.today():
                membership = None

        return {**client.model_dump(), "membership": membership}

    def create_client(self, data: ClientsRequest):
        client = self.db.clients.create(data)
        self.db.commit()
        return client

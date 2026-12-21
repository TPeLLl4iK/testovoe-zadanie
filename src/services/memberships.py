from datetime import date, timedelta

from src.exceptions import MembershipAlreadyActiveError, MembershipIsNotActiveError
from src.schemas.memberships import MembershipsAdd
from src.services.base import BaseService
from src.services.clients import ClientsService
from src.services.tariffs import TarrifsService
from src.services.visits import VisitsService


class MembershipsService(BaseService):

    def check_time_membership(self, client_id):
        membership = self.db.memberships.get_latest(client_id)
        
        if membership is None or not membership.is_membership_active:
            return None

        if membership.membership_end < date.today():
            self.db.memberships.deactivate_membership(membership.id)
            self.db.commit()
            return None

        return membership

    def sell_membership(self, client_id: int, plan_id: int):
        membership = self.check_time_membership(client_id)

        if membership is None:
            ClientsService(self.db).get_client(id=client_id)

        elif membership.is_membership_active:
            raise MembershipAlreadyActiveError

        tariff = TarrifsService(self.db).get_one_tariff(plan_id)
        today = date.today()
        data = MembershipsAdd(
            client_id=client_id,
            plan_id=tariff.id,
            remaining_lessons=tariff.lessons_count,
            membership_start=today,
            membership_end=today + timedelta(days=tariff.duration),
        )
        self.db.memberships.create(data)
        self.db.commit()

    def mark_visit(self, client_id: int):
        ClientsService(self.db).get_client(id=client_id)
        membership = self.check_time_membership(client_id)

        if membership is None or not membership.is_membership_active:
            raise MembershipIsNotActiveError

        if membership.remaining_lessons is None:
            VisitsService(self.db).create_visit(client_id)
            self.db.commit()
            return None

        remaining = self.db.memberships.decrease_remaining_lessons(membership.id)

        if remaining is None:
            raise MembershipIsNotActiveError

        VisitsService(self.db).create_visit(client_id)
        self.db.commit()
        return remaining

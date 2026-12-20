from datetime import date

from sqlalchemy import ForeignKey, true
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.database import Base
from src.models.clients import ClientsORM
from src.models.tariffs import TarrifsORM


class MembershipsORM(Base):
    __tablename__ = "memberships"

    id: Mapped[int] = mapped_column(primary_key=True)
    client_id: Mapped[int] = mapped_column(ForeignKey("clients.id"))
    tariff_id: Mapped[int] = mapped_column(ForeignKey("tarrifs.id"))
    remaining_lessons: Mapped[int | None]
    membership_start: Mapped[date]
    membership_end: Mapped[date]
    is_membership_active: Mapped[bool] = mapped_column(default=True, server_default=true())

    client: Mapped[ClientsORM] = relationship(back_populates="memberships")
    tariff: Mapped[TarrifsORM] = relationship()

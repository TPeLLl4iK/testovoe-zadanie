from sqlalchemy.orm import Mapped, mapped_column

from src.database import Base

class TarrifsORM(Base):
    __tablename__ = 'tarrifs'

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    lessons_count: Mapped[int | None]
    duration: Mapped[int]
    price: Mapped[int]
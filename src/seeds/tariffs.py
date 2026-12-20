from sqlalchemy.dialects.sqlite import insert

from src.database import session_maker
from src.models.tariffs import TarrifsORM

TARIFFS = [
    {
        "id": 1,
        "name": "Разовое",
        "lessons_count": 1,
        "duration": 7,
        "price": 1000,
    },
    {
        "id": 2,
        "name": "8 занятий",
        "lessons_count": 8,
        "duration": 30,
        "price": 6000,
    },
    {
        "id": 3,
        "name": "Безлимит",
        "lessons_count": None,
        "duration": 30,
        "price": 9000,
    },
]

def seed_tariffs(session_factory=session_maker):
    stmt = (
        insert(TarrifsORM)
        .values(TARIFFS)
        .on_conflict_do_nothing(
            index_elements=[TarrifsORM.id]
        )
    )

    with session_factory() as session:
        session.execute(stmt)
        session.commit()

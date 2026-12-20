from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from src.config import settings

engine = create_engine(url=settings.DATABASE_URL)

session_maker = sessionmaker(bind=engine, expire_on_commit=True)


class Base(DeclarativeBase):
    pass

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import URL, create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import NullPool

from src.database import Base
from src.main import app
from src.seeds.tariffs import seed_tariffs
from src.utils.db_manager import DBManager
from src.utils.dependencies import get_db


@pytest.fixture
def setup_database(tmp_path):
    url = URL.create("sqlite", database=str(tmp_path / "test.db"))
    engine = create_engine(url, poolclass=NullPool)
    test_session_maker = sessionmaker(bind=engine)

    try:
        Base.metadata.create_all(engine)
        seed_tariffs(session_factory=test_session_maker)
        yield test_session_maker
    finally:
        engine.dispose()


@pytest.fixture
def test_api(setup_database):
    def get_test_db():
        with DBManager(session_factory=setup_database) as db:
            yield db

    app.dependency_overrides[get_db] = get_test_db
    try:
        with TestClient(app) as client:
            yield client
    finally:
        app.dependency_overrides.pop(get_db)

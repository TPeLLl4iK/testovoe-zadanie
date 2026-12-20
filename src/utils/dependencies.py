from fastapi import Depends
from typing import Annotated

from src.database import session_maker
from src.utils.db_manager import DBManager

def get_db():
    with DBManager(session_factory=session_maker) as db:
        yield db


DBDep = Annotated[DBManager, Depends(get_db)]
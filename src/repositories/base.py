from pydantic import BaseModel
from sqlalchemy import select, insert
from sqlalchemy.exc import NoResultFound

from src.database import Base
from src.exceptions import ObjectNotFoundError

class BaseRepository:
    model: type[Base] | None = None
    schema: type[BaseModel] | None = None

    def __init__(self, session):
        self.session = session

    def get_all(self, *filter, **filter_by):
        query = select(self.model).filter(*filter).filter_by(**filter_by)
        result = self.session.execute(query)
        return [self.schema.model_validate(model, from_attributes=True) for model in result.scalars().all()]

    def get_one(self, **filter_by):
        query = select(self.model).filter_by(**filter_by)
        result = self.session.execute(query)
        try:
            model = result.scalars().one()
        except NoResultFound:
            raise ObjectNotFoundError
        return self.schema.model_validate(model, from_attributes=True)
    
    def create(self, data: BaseModel):
        query = insert(self.model).values(**data.model_dump()).returning(self.model)
        result = self.session.execute(query)
        model = result.scalars().one()
        return self.schema.model_validate(model, from_attributes=True)

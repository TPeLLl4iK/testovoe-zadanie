from sqlite3 import SQLITE_CONSTRAINT_UNIQUE
from typing import Annotated

from fastapi import APIRouter, Body, Query
from sqlalchemy.exc import IntegrityError

from src.exceptions import (
    ClientAlreadyExistHTTPError,
    ClientNotFoundError,
    ClientNotFoundHTTPError,
    MembershipAlreadyActiveError,
    MembershipAlreadyActiveHTTPError,
    MembershipIsNotActiveError,
    MembershipIsNotActiveHTTPError,
    TariffNotFoundError,
    TariffNotFoundHTTPError,
)
from src.schemas.clients import ClientsRequest
from src.services.clients import ClientsService
from src.services.memberships import MembershipsService
from src.services.visits import VisitsService
from src.utils.dependencies import DBDep

router = APIRouter(prefix="/clients", tags=["Управление клиентами"])


@router.post("", summary="Создать клиента", status_code=201)
def create_client(
    db: DBDep,
    data: Annotated[
        ClientsRequest,
        Body(openapi_examples=
             {
            "maxim": {"value": {"name": "Максим", "phone": "+70000000001"}}
            }
        ),
    ],
):
    try:
        result = ClientsService(db).create_client(data)
    except IntegrityError as exc:
        if exc.orig.sqlite_errorcode == SQLITE_CONSTRAINT_UNIQUE:
            raise ClientAlreadyExistHTTPError
        raise
    return {"status": "added", "data": result}


@router.get("/{id}", summary="Получить клиента и его активный абонемент")
def get_client(db: DBDep, id: int):
    try:
        return ClientsService(db).get_client_with_membership(id=id)
    except ClientNotFoundError:
        raise ClientNotFoundHTTPError


@router.get("", summary="Получить клиента по номеру телефона")
def get_client_by_phone(
    db: DBDep,
    phone: str,
):
    try:
        return ClientsService(db).get_client_with_membership(phone=phone)
    
    except ClientNotFoundError:
        raise ClientNotFoundHTTPError


@router.post("/{id}/memberships", summary="Продать абонемент", status_code=201)
def sell_membership(db: DBDep, id: int, plan_id: Annotated[int, Body(embed=True)]):
    try:
        MembershipsService(db).sell_membership(id, plan_id)
    except ClientNotFoundError:
        raise ClientNotFoundHTTPError
    
    except TariffNotFoundError:
        raise TariffNotFoundHTTPError
    
    except MembershipAlreadyActiveError:
        raise MembershipAlreadyActiveHTTPError

    return {"message": "Абонемент продан"}


@router.post("/{id}/visits", summary='Отметить посещение', status_code=201)
def mark_visit(db: DBDep, id: int):
    try:
        remaining_lessons = MembershipsService(db).mark_visit(id)
    except ClientNotFoundError:
        raise ClientNotFoundHTTPError
    
    except MembershipIsNotActiveError:
        raise MembershipIsNotActiveHTTPError

    return {"remaining_lessons": remaining_lessons}

@router.get('/{id}/visits', summary='Получить посещения клиента')
def get_visits(db: DBDep, id: int):
    return VisitsService(db).get_visits(id)
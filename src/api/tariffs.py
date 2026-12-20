from fastapi import APIRouter

from src.utils.dependencies import DBDep
from src.services.tariffs import TarrifsService

router = APIRouter(prefix='/plans', tags=["Управление тарифами"])

@router.get('', summary='Получить все тарифы')
def get_tarrifs(db: DBDep):
    return TarrifsService(db).get_tariffs()
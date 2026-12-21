from fastapi import HTTPException

class MainUnknownError(Exception):
    detail = 'Непрдевиденная ошибка'

    def __init__(self, *args, **kwargs):
        super().__init__(self.detail, *args, **kwargs)

class ObjectNotFoundError(MainUnknownError):
    detail = 'Объект не найден'

class MembershipAlreadyActiveError(MainUnknownError):
    detail = 'Абонемент уже активирован'

class TariffNotFoundError(MainUnknownError):
    detail = 'Тариф не найден'

class MembershipIsNotActiveError(MainUnknownError):
    detail = 'Нет активного абонемента'

class ClientAlreadyExistError(MainUnknownError):
    detail = 'Клиент с таким телефоном уже существует'

class ClientNotFoundError(MainUnknownError):
    detail = 'Клиент не найден'
    
class MainUnknownHTTPError(HTTPException):
    status_code = 500
    detail = 'Непрдевиденная ошибка'
    
    def __init__(self):
        super().__init__(status_code=self.status_code, detail=self.detail)

class ClientNotFoundHTTPError(MainUnknownHTTPError):
    detail = 'Клиент не найден'
    status_code = 404

class TariffNotFoundHTTPError(MainUnknownHTTPError):
    detail = TariffNotFoundError.detail
    status_code = 404

class MembershipAlreadyActiveHTTPError(MainUnknownHTTPError):
    detail = MembershipAlreadyActiveError.detail
    status_code = 409

class ClientAlreadyExistHTTPError(MainUnknownHTTPError):
    detail = 'Клиент с таким телефоном уже существует'
    status_code = 409

class MembershipIsNotActiveHTTPError(MainUnknownHTTPError):
    detail = 'Нет активного абонемента'
    status_code = 400

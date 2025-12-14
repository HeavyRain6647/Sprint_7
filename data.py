class Urls:
    BASE_URL = 'https://qa-scooter.praktikum-services.ru'
    CREATE_COURIER = f'{BASE_URL}/api/v1/courier'
    LOGIN_COURIER = f'{BASE_URL}/api/v1/courier/login'
    ORDERS = f'{BASE_URL}/api/v1/orders'

class ErrorMessages:
    LOGIN_IN_USE = "Этот логин уже используется"
    create_missing_data = "Недостаточно данных для создания учетной записи"
    login_missing_data = "Недостаточно данных для входа"
    account_not_found = "Учетная запись не найдена"
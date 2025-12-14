import pytest
import requests
from data import Urls
from helpers import register_new_courier_payload

@pytest.fixture(scope='function')
def courier_data():
    """Фикстура создает курьера, возвращает данные и удаляет его после теста"""
    # 1. Создаем данные
    payload = register_new_courier_payload()
    
    # 2. Регистрируем курьера
    requests.post(Urls.CREATE_COURIER, data=payload)
    
    # 3. Возвращаем данные в тест
    yield payload
    
    # 4. Teardown (удаление курьера после теста)
    # Сначала нужно залогиниться, чтобы получить ID для удаления
    login_payload = {
        "login": payload["login"], 
        "password": payload["password"]
    }
    response_login = requests.post(Urls.LOGIN_COURIER, data=login_payload)
    
    if response_login.status_code == 200:
        courier_id = response_login.json()['id']
        requests.delete(f"{Urls.CREATE_COURIER}/{courier_id}")
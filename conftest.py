import pytest
import requests
from urls import Urls
from helpers import register_new_courier_payload

@pytest.fixture(scope='function')
def courier_data():
    """Создает курьера ДО теста и удаляет ПОСЛЕ (для тестов логина и дублей)"""
    payload = register_new_courier_payload()
    requests.post(Urls.CREATE_COURIER, data=payload)
    
    yield payload
    
    # Teardown: удаление
    login_payload = {"login": payload["login"], "password": payload["password"]}
    response_login = requests.post(Urls.LOGIN_COURIER, data=login_payload)
    if response_login.status_code == 200:
        courier_id = response_login.json()['id']
        requests.delete(f"{Urls.CREATE_COURIER}/{courier_id}")

@pytest.fixture(scope='function')
def payload_for_create():
    """Только генерирует данные. Удаляет курьера ПОСЛЕ теста, если он был создан"""
    payload = register_new_courier_payload()
    
    yield payload
    
    # Teardown: удаление
    login_payload = {"login": payload["login"], "password": payload["password"]}
    response_login = requests.post(Urls.LOGIN_COURIER, data=login_payload)
    if response_login.status_code == 200:
        courier_id = response_login.json()['id']
        requests.delete(f"{Urls.CREATE_COURIER}/{courier_id}")
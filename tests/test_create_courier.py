import pytest
import requests
import allure
from urls import Urls
from data import ErrorMessages
from helpers import register_new_courier_payload

@allure.suite('Создание курьера')
class TestCreateCourier:

    @allure.title('Успешное создание курьера')
    def test_create_courier_success(self, payload_for_create):
        payload = payload_for_create
        
        with allure.step('Запрос на создание курьера'):
            response = requests.post(Urls.CREATE_COURIER, data=payload)
        
        assert response.status_code == 201
        assert response.json() == {"ok": True}

    @allure.title('Нельзя создать двух одинаковых курьеров')
    def test_create_duplicate_courier(self, courier_data):
        payload = courier_data
        
        with allure.step('Запрос на создание дубликата'):
            response = requests.post(Urls.CREATE_COURIER, data=payload)
        
        assert response.status_code == 409
        assert response.json()['message'] == ErrorMessages.LOGIN_IN_USE

    @allure.title('Создание курьера без обязательного поля')
    @pytest.mark.parametrize("missing_field", ["login", "password", "firstName"])
    def test_create_courier_missing_field(self, missing_field):
        payload = register_new_courier_payload()
        payload.pop(missing_field)
        
        with allure.step(f'Запрос на создание без поля {missing_field}'):
            response = requests.post(Urls.CREATE_COURIER, data=payload)
        
        assert response.status_code == 400
        assert response.json()['message'] == ErrorMessages.create_missing_data
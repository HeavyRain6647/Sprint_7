import pytest
import requests
import allure
from data import Urls, ErrorMessages
from helpers import register_new_courier_payload

@allure.suite('Создание курьера')
class TestCreateCourier:

    @allure.title('Успешное создание курьера')
    def test_create_courier_success(self):
        payload = register_new_courier_payload()
        response = requests.post(Urls.CREATE_COURIER, data=payload)
        
        assert response.status_code == 201
        assert response.json() == {"ok": True}
        
        # Очистка (удаление) созданного курьера для идемпотентности теста
        # (В реальном проекте это лучше вынести в teardown)
        login_response = requests.post(Urls.LOGIN_COURIER, data={"login": payload["login"], "password": payload["password"]})
        if login_response.status_code == 200:
             courier_id = login_response.json()['id']
             requests.delete(f"{Urls.CREATE_COURIER}/{courier_id}")

    @allure.title('Нельзя создать двух одинаковых курьеров')
    def test_create_duplicate_courier(self):
        payload = register_new_courier_payload()
        # Первый запрос - создание
        requests.post(Urls.CREATE_COURIER, data=payload)
        # Второй запрос - дубль
        response = requests.post(Urls.CREATE_COURIER, data=payload)
        
        assert response.status_code == 409
        assert response.json()['message'] == ErrorMessages.LOGIN_IN_USE

    @allure.title('Создание курьера без обязательного поля')
    @pytest.mark.parametrize("missing_field", ["login", "password", "firstName"])
    def test_create_courier_missing_field(self, missing_field):
        payload = register_new_courier_payload()
        payload.pop(missing_field) # Удаляем одно из полей
        
        response = requests.post(Urls.CREATE_COURIER, data=payload)
        
        assert response.status_code == 400
        assert response.json()['message'] == ErrorMessages.create_missing_data
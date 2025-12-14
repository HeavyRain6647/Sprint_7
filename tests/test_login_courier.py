import pytest
import requests
import allure
from data import Urls, ErrorMessages

@allure.suite('Логин курьера')
class TestLoginCourier:

    @allure.title('Успешная авторизация курьера')
    def test_login_courier_success(self, courier_data):
        payload = {
            "login": courier_data["login"],
            "password": courier_data["password"]
        }
        response = requests.post(Urls.LOGIN_COURIER, data=payload)
        
        assert response.status_code == 200
        assert "id" in response.json()

    @allure.title('Авторизация с неправильным паролем')
    def test_login_wrong_password(self, courier_data):
        payload = {
            "login": courier_data["login"],
            "password": "wrong_password"
        }
        response = requests.post(Urls.LOGIN_COURIER, data=payload)
        
        assert response.status_code == 404
        assert response.json()['message'] == ErrorMessages.account_not_found

    @allure.title('Авторизация без логина или пароля')
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_login_missing_field(self, courier_data, missing_field):
        payload = {
            "login": courier_data["login"],
            "password": courier_data["password"]
        }
        payload.pop(missing_field) # Удаляем поле
        
        response = requests.post(Urls.LOGIN_COURIER, data=payload)
        
        assert response.status_code == 400
        assert response.json()['message'] == ErrorMessages.login_missing_data

    @allure.title('Авторизация под несуществующим пользователем')
    def test_login_non_existent_user(self):
        payload = {"login": "non_exist_user_123", "password": "123"}
        response = requests.post(Urls.LOGIN_COURIER, data=payload)
        
        assert response.status_code == 404
        assert response.json()['message'] == ErrorMessages.account_not_found
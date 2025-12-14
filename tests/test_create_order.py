import pytest
import requests
import json
import allure
from data import Urls

@allure.suite('Создание заказа')
class TestCreateOrder:

    @allure.title('Создание заказа с разными цветами')
    @pytest.mark.parametrize("color", [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        []
    ])
    def test_create_order(self, color):
        payload = {
            "firstName": "Naruto",
            "lastName": "Uchiha",
            "address": "Konoha, 142 apt.",
            "metroStation": 4,
            "phone": "+7 800 355 35 35",
            "rentTime": 5,
            "deliveryDate": "2024-06-06",
            "comment": "Saske, come back to Konoha",
            "color": color
        }
        
        # json=payload автоматически ставит нужный заголовок Content-Type
        response = requests.post(Urls.ORDERS, json=payload) 
        
        assert response.status_code == 201
        assert "track" in response.json()
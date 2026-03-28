import requests
import allure
from urls import Urls

@allure.suite('Получение списка заказов')
class TestListOrders:

    @allure.title('Получение списка заказов')
    def test_get_list_orders(self):
        with allure.step('Запрос списка заказов'):
            response = requests.get(Urls.ORDERS)
        
        assert response.status_code == 200
        assert type(response.json()['orders']) == list
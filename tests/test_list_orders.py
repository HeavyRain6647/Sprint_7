import requests
import allure
from data import Urls

@allure.suite('Получение списка заказов')
class TestListOrders:

    @allure.title('Получение списка заказов содержит список')
    def test_get_list_orders(self):
        response = requests.get(Urls.ORDERS)
        
        assert response.status_code == 200
        assert type(response.json()['orders']) == list
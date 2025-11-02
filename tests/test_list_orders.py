import requests
import allure
import requests
from urls import OrderUrls


@allure.feature("Список заказов")
class TestListOrders:
    @allure.title ("Проверка, что в тело ответа возвращается список заказов")
    def test_list_orders(self):
        response = requests.get(url=OrderUrls.ORDERS)
        assert response.status_code == 200 and 'orders' in response.json()
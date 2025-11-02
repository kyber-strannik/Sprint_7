import pytest
import requests
import allure
import requests
from urls import OrderUrls


@allure.feature("Создание заказа")
class TestCreateOrder:
    @allure.title ("можно указать один из цветов — BLACK или GREY;можно указать оба цвета;можно совсем не указывать цвет;тело ответа содержит track.")
    @pytest.mark.parametrize("color", [["BLACK"], ["GREY"], ["BLACK", "GREY"], []])
    def test_create_order_parametrized(self, data_order, color):
        data_order["color"]=color
        response = requests.post(url=OrderUrls.ORDERS, json=data_order)
        assert response.status_code == 201 and 'track' in response.json()
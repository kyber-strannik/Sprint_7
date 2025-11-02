import pytest
import requests
import allure
import requests
import random
from urls import CourierUrls


@allure.feature("Создание курьера")
class TestCreateCourier:
    @allure.title ("курьера можно создать, успешный запрос возвращает ok:true")
    def test_create_courier(self, new_courier):
        response = requests.post(url=CourierUrls.CREATE_COURIER, json=new_courier)
        assert response.status_code == 201 and response.json() == {"ok": True}

    @allure.title ("Нельзя создать двух одинаковых курьеров. Если создать пользователя с логином, который уже есть, возвращается ошибка")
    def test_duplicate_courier(self,new_courier):
        requests.post(url=CourierUrls.CREATE_COURIER, json=new_courier)
        response = requests.post(url=CourierUrls.CREATE_COURIER, json=new_courier)
        assert response.status_code == 409 and 'Этот логин уже используется. Попробуйте другой.' in response.json()['message']
    
    @allure.title ("Чтобы создать курьера, нужно передать в ручку все обязательные поля. Если одного из полей нет, запрос возвращает ошибку ")    
    def test_courier_required_fields(self, new_courier):
        new_courier.pop(random.choice(list(new_courier.keys())[:2]))
        response = requests.post(url=CourierUrls.CREATE_COURIER, json=new_courier)
        assert response.status_code == 400 and 'Недостаточно данных для создания учетной записи' in response.json()['message']




import pytest
import requests
import allure
import requests
from urls import CourierUrls


@allure.feature("Логин курьера")
class TestLoginCourier:
    @allure.title ("Курьер может авторизоваться,успешный запрос возвращает id")
    def test_login_courier(self, register_new_courier_and_return_login_password):
        courier_data = register_new_courier_and_return_login_password
        new_courier = {
        "login": courier_data[0],
        "password": courier_data[1],
        "firstName": courier_data[2]
        }        
        new_courier.popitem()
        response = requests.post(url=CourierUrls.LOGIN_COURIER, json=new_courier)
        assert response.status_code == 200 and 'id' in response.json()

    @allure.title ("Для авторизации нужно передать все обязательные поля, если какого-то поля нет, запрос возвращает ошибку")
    @pytest.mark.parametrize("empty_value", ["login", "password"])
    def test_courier_required_fields(self, new_courier, empty_value):
        requests.post(url=CourierUrls.CREATE_COURIER, json=new_courier)  
        new_courier.popitem()
        new_courier.pop(empty_value)      
        #без login запрос падает, ждём минуту
        response = requests.post(url=CourierUrls.LOGIN_COURIER, data=new_courier)
        assert response.status_code == 400 and 'Недостаточно данных для входа' in response.json()['message']
        

    @allure.title ("Cистема вернёт ошибку, если неправильно указать логин или пароль. Если авторизоваться под несуществующим пользователем, запрос возвращает ошибку")
    @pytest.mark.parametrize("test_value", ["login", "password"])
    def test_courier_incorrect_user(self, new_courier, test_value):
        requests.post(url=CourierUrls.CREATE_COURIER, json=new_courier)
        new_courier.popitem()
        new_courier[test_value] = 'test_value'
        response = requests.post(url=CourierUrls.LOGIN_COURIER, json=new_courier)
        assert response.status_code == 404 and 'Учетная запись не найдена' in response.json()['message']
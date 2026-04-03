import allure

from data import (
    COURIER_LOGIN_BODY_MISSING_LOGIN,
    NONEXISTENT_COURIER_LOGIN,
    UNREGISTERED_COURIER_LOGIN,
    UNREGISTERED_COURIER_PASSWORD,
    WRONG_COURIER_PASSWORD,
)


@allure.feature('Курьер')
@allure.story('Авторизация курьера')
class TestCourierLogin:
    @allure.title('Успешный логин — в ответе есть id')
    def test_courier_login_success_returns_id(self, courier_client, registered_courier):
        response = courier_client.login_courier(
            registered_courier['login'],
            registered_courier['password'],
        )
        body = response.json()
        assert (
            response.status_code == 200
            and 'id' in body
            and isinstance(body['id'], int)
        )

    @allure.title('В теле нет login — ответ 400')
    def test_courier_login_missing_login_field_bad_request(self, courier_client):
        response = courier_client.login_courier_raw(COURIER_LOGIN_BODY_MISSING_LOGIN)
        assert (
            response.status_code == 400
            and response.json().get('code') == 400
            and 'message' in response.json()
        )

    @allure.title('Неверный пароль — 404')
    def test_courier_login_wrong_password_not_found(self, courier_client, registered_courier):
        response = courier_client.login_courier(
            registered_courier['login'],
            WRONG_COURIER_PASSWORD,
        )
        assert (
            response.status_code == 404
            and response.json().get('code') == 404
            and 'message' in response.json()
        )

    @allure.title('Неверный логин — 404')
    def test_courier_login_wrong_login_not_found(self, courier_client, registered_courier):
        response = courier_client.login_courier(
            NONEXISTENT_COURIER_LOGIN,
            registered_courier['password'],
        )
        assert (
            response.status_code == 404
            and response.json().get('code') == 404
            and 'message' in response.json()
        )

    @allure.title('Пользователь не регистрировался — 404')
    def test_courier_login_nonexistent_user_not_found(self, courier_client):
        response = courier_client.login_courier(
            UNREGISTERED_COURIER_LOGIN,
            UNREGISTERED_COURIER_PASSWORD,
        )
        assert (
            response.status_code == 404
            and response.json().get('code') == 404
            and 'message' in response.json()
        )

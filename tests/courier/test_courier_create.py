import allure
import pytest

from methods.courier_methods import CourierMethods


@allure.feature('Курьер')
@allure.story('Создание курьера')
class TestCourierCreate:
    @allure.title('Успешное создание курьера')
    def test_courier_create_success(self, courier_client, courier_payload_cleanup):
        response = courier_client.create_courier(courier_payload_cleanup)
        assert response.status_code == 201 and response.json() == {'ok': True}

    @allure.title('Два курьера с одним логином — ошибка 409')
    def test_courier_create_duplicate_login_conflict(
        self, courier_client, courier_already_created
    ):
        payload = courier_already_created
        second = courier_client.create_courier(payload)
        assert (
            second.status_code == 409
            and second.json().get('code') == 409
            and 'message' in second.json()
        )

    @allure.title('Создание курьера без обязательного поля — 400')
    @pytest.mark.parametrize('missing_field', ('login', 'password'))
    def test_courier_create_missing_required_field_bad_request(
        self, courier_client, missing_field
    ):
        payload = CourierMethods.generate_courier_data()
        del payload[missing_field]
        response = courier_client.create_courier(payload)
        assert (
            response.status_code == 400
            and response.json().get('code') == 400
            and 'message' in response.json()
        )

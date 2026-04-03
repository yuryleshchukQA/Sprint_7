import allure
import requests
import random
import string

from data import (
    BASE_URL,
    COURIER_LOGIN_URL,
    COURIER_RANDOM_FIELD_LENGTH,
    COURIER_URL,
    REQUEST_TIMEOUT,
)


class CourierMethods:
    def __init__(self):
        self.headers = {'Content-Type': 'application/json'}

    @allure.step('Создать курьера')
    def create_courier(self, params=None):
        if params is None:
            params = self.generate_courier_data()
        response = requests.post(
            f'{BASE_URL}{COURIER_URL}',
            json=params,
            headers=self.headers,
            timeout=REQUEST_TIMEOUT,
        )
        return response

    @allure.step('Авторизация курьера')
    def login_courier(self, login, password):
        response = requests.post(
            f'{BASE_URL}{COURIER_LOGIN_URL}',
            json={'login': login, 'password': password},
            headers=self.headers,
            timeout=REQUEST_TIMEOUT,
        )
        return response

    @allure.step('Авторизация курьера (сырое тело запроса)')
    def login_courier_raw(self, payload):
        return requests.post(
            f'{BASE_URL}{COURIER_LOGIN_URL}',
            json=payload,
            headers=self.headers,
            timeout=REQUEST_TIMEOUT,
        )

    @allure.step('Удалить курьера')
    def delete_courier(self, courier_id):
        return requests.delete(
            f'{BASE_URL}{COURIER_URL}/{courier_id}',
            timeout=REQUEST_TIMEOUT,
        )

    def get_courier(self, name, lastname):
        response = requests.get(f'{BASE_URL}{COURIER_URL}id', params={'name': name, 'lastname': lastname})
        return response


    @staticmethod
    def generate_courier_data():
        def generate_random_string(length):
            letters = string.ascii_lowercase
            random_string = ''.join(random.choice(letters) for i in range(length))
            return random_string

        login = generate_random_string(COURIER_RANDOM_FIELD_LENGTH)
        password = generate_random_string(COURIER_RANDOM_FIELD_LENGTH)
        first_name = generate_random_string(COURIER_RANDOM_FIELD_LENGTH)

        payload = {
            "login": login,
            "password": password,
            "firstName": first_name
        }

        return payload

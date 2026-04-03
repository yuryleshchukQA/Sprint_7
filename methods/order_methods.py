import allure
import requests

from data import BASE_URL, ORDER_URL, REQUEST_TIMEOUT


class OrderMethods:
    def __init__(self):
        self.url = f'{BASE_URL}{ORDER_URL}'
        self.headers = {'Content-Type': 'application/json'}

    @allure.step('Создание заказа')
    def post_order(self, params):
        response = requests.post(
            self.url, json=params, headers=self.headers, timeout=REQUEST_TIMEOUT
        )
        return response

    @allure.step('Отмена заказа по номеру track')
    def cancel_order(self, track):
        return requests.put(
            f'{self.url}/cancel',
            params={'track': track},
            timeout=REQUEST_TIMEOUT,
        )

    @allure.step('Получить список заказов')
    def get_orders_list(self):
        return requests.get(self.url, timeout=REQUEST_TIMEOUT)

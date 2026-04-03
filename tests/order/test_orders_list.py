import allure


@allure.feature('Заказы')
@allure.story('Список заказов')
class TestOrdersList:
    @allure.title('Список заказов — массив в поле orders')
    def test_orders_list_returns_orders_array(self, order_client):
        response = order_client.get_orders_list()
        body = response.json()
        assert response.status_code == 200 and 'orders' in body and isinstance(
            body['orders'], list
        )

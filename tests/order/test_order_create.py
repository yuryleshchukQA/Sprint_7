import allure
import pytest

from data import BASE_ORDER_PAYLOAD


@allure.feature('Заказы')
@allure.story('Создание заказа')
class TestOrderCreate:
    @pytest.mark.parametrize(
        'color',
        (
            pytest.param(['BLACK'], id='black'),
            pytest.param(['GREY'], id='grey'),
            pytest.param(['BLACK', 'GREY'], id='both_colors'),
            pytest.param(None, id='without_color'),
        ),
    )
    def test_order_create_with_color_variants(
        self, order_client, order_tracks_cleanup, color
    ):
        payload = {**BASE_ORDER_PAYLOAD}
        if color is not None:
            payload['color'] = color

        response = order_client.post_order(payload)
        body = response.json()
        assert (
            response.status_code == 201
            and 'track' in body
            and isinstance(body['track'], int)
        )
        order_tracks_cleanup.append(body['track'])

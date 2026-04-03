import pytest

from methods.courier_methods import CourierMethods
from methods.order_methods import OrderMethods


@pytest.fixture
def courier_client():
    return CourierMethods()


@pytest.fixture
def order_client():
    return OrderMethods()


@pytest.fixture
def courier_payload_cleanup(courier_client):
    payload = CourierMethods.generate_courier_data()
    yield payload

    login_r = courier_client.login_courier(payload['login'], payload['password'])
    if login_r.status_code == 200:
        courier_id = login_r.json()['id']
        delete_r = courier_client.delete_courier(courier_id)
        assert delete_r.status_code == 200 and delete_r.json() == {'ok': True}, delete_r.text


@pytest.fixture
def courier_already_created(courier_client):
    payload = CourierMethods.generate_courier_data()
    courier_client.create_courier(payload)
    yield payload

    login_r = courier_client.login_courier(payload['login'], payload['password'])
    if login_r.status_code == 200:
        courier_id = login_r.json()['id']
        delete_r = courier_client.delete_courier(courier_id)
        assert delete_r.status_code == 200 and delete_r.json() == {'ok': True}, delete_r.text


@pytest.fixture
def order_tracks_cleanup(order_client):
    tracks = []
    yield tracks

    for track in tracks:
        cancel_r = order_client.cancel_order(track)
        if cancel_r.status_code == 200:
            assert cancel_r.json() == {'ok': True}, cancel_r.text
        elif cancel_r.status_code == 409:
            pass
        else:
            raise AssertionError(cancel_r.text)


@pytest.fixture
def registered_courier(courier_client):
    payload = CourierMethods.generate_courier_data()
    create_r = courier_client.create_courier(payload)
    assert create_r.status_code == 201 and create_r.json() == {'ok': True}, create_r.text

    login_r = courier_client.login_courier(payload['login'], payload['password'])
    assert login_r.status_code == 200 and isinstance(login_r.json()['id'], int), login_r.text
    courier_id = login_r.json()['id']

    yield payload

    delete_r = courier_client.delete_courier(courier_id)
    assert delete_r.status_code == 200 and delete_r.json() == {'ok': True}, delete_r.text

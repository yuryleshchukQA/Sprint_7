BASE_URL = 'https://qa-scooter.praktikum-services.ru/api/v1'
COURIER_URL = '/courier'
COURIER_LOGIN_URL = '/courier/login'
ORDER_URL = '/orders'

REQUEST_TIMEOUT = 45

COURIER_RANDOM_FIELD_LENGTH = 10

BASE_ORDER_PAYLOAD = {
    'firstName': 'Ivan',
    'lastName': 'Testov',
    'address': 'Moscow, test st. 1',
    'metroStation': 4,
    'phone': '+79991234567',
    'rentTime': 2,
    'deliveryDate': '2026-06-15',
    'comment': 'autotest',
}

WRONG_COURIER_PASSWORD = 'wrong_password_value'
NONEXISTENT_COURIER_LOGIN = 'nonexistent_login_xyz'
COURIER_LOGIN_BODY_MISSING_LOGIN = {'password': 'any_password'}
UNREGISTERED_COURIER_LOGIN = 'ghost_autotest_login_z9k2m'
UNREGISTERED_COURIER_PASSWORD = 'ghost_autotest_pass_x7q1'

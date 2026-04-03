# Sprint 7 — автотесты API «Яндекс Самокат»

**Базовый URL API:** `https://qa-scooter.praktikum-services.ru/api/v1` (задаётся в `data.py`).

## Что покрыто тестами

| Ручка | Файл с тестами | Класс |
|--------|----------------|--------|
| Создание курьера | `tests/courier/test_courier_create.py` | `TestCourierCreate` |
| Логин курьера | `tests/courier/test_courier_login.py` | `TestCourierLogin` |
| Создание заказа | `tests/order/test_order_create.py` | `TestOrderCreate` |
| Список заказов | `tests/order/test_orders_list.py` | `TestOrdersList` |

Проверяются **HTTP-код** и **тело ответа**. После тестов тестовые курьеры удаляются, заказы отменяются (логика в `tests/conftest.py` через фикстуры с `yield`).

## Структура репозитория

```
Sprint_7/
├── data.py                 # URL, таймаут, тестовые константы и шаблон тела заказа
├── pytest.ini              # testpaths, pythonpath, allure-results
├── requirements.txt
├── methods/
│   ├── courier_methods.py  # POST /courier, /courier/login, DELETE …
│   └── order_methods.py    # POST /orders, PUT отмена, GET список
└── tests/
    ├── conftest.py         # фикстуры (клиенты API, очистка данных)
    ├── courier/
    └── order/
```
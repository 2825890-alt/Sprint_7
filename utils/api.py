import requests

from utils.config import (
    COURIER_DELETE_URL,
    COURIER_LOGIN_URL,
    COURIER_URL,
    ORDERS_URL,
)

TIMEOUT = 10  # секунды; учебный стенд может отвечать медленно


def post_create_courier(payload):
    """Запрос на создание курьера."""
    return requests.post(COURIER_URL, json=payload, timeout=TIMEOUT)


def post_login_courier(payload):
    """Запрос на логин курьера (возвращает id)."""
    return requests.post(COURIER_LOGIN_URL, json=payload, timeout=TIMEOUT)


def delete_courier(courier_id):
    """Запрос на удаление курьера по id."""
    return requests.delete(f'{COURIER_DELETE_URL}/{courier_id}', timeout=TIMEOUT)


def post_create_order(payload):
    """Запрос на создание заказа."""
    return requests.post(ORDERS_URL, json=payload, timeout=TIMEOUT)


def get_orders(params=None):
    """Запрос на получение списка заказов (query-параметры: courierId, nearestStation, limit, page)."""
    return requests.get(ORDERS_URL, params=params, timeout=TIMEOUT)

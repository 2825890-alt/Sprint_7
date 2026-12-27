import random
import string
from datetime import date, timedelta


def generate_random_string(length=10):
    """Генерирует случайную строку из строчных латинских букв."""
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))


def get_courier_payload(login_length=10, password_length=10, first_name_length=10):
    """Уникальные данные курьера (login, password, firstName)."""
    return {
        'login': generate_random_string(login_length),
        'password': generate_random_string(password_length),
        'firstName': generate_random_string(first_name_length),
    }


def get_order_payload(colors=None):
    """Данные заказа. colors=None — ключ 'color' в теле запроса отсутствует."""
    payload = {
        'firstName': 'Naruto',
        'lastName': 'Uchiha',
        'address': 'Konoha, 142 apt.',
        'metroStation': 4,
        'phone': '+7 800 355 35 35',
        'rentTime': 5,
        'deliveryDate': (date.today() + timedelta(days=1)).isoformat(),
        'comment': 'Saske, come back to Konoha',
    }
    if colors is not None:
        payload['color'] = colors
    return payload

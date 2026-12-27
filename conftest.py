import pytest

from utils.api import delete_courier, post_create_courier, post_login_courier
from utils.data import get_courier_payload


def _delete_courier_by_credentials(credentials):
    """Логинится и удаляет курьера (чистим базу после тестов).

    Ошибки подавляем намеренно: сбой очистки не должен ломать прогон.
    """
    try:
        response = post_login_courier({
            'login': credentials['login'],
            'password': credentials['password'],
        })
        if response.status_code == 200:
            courier_id = response.json().get('id')
            if courier_id:
                delete_courier(courier_id)
    except Exception as error:  # noqa: BLE001
        print(f'Не удалось удалить курьера {credentials.get("login")}: {error}')


@pytest.fixture
def courier_payload():
    """Уникальные данные курьера, без регистрации в сервисе."""
    return get_courier_payload()


@pytest.fixture
def courier_with_cleanup():
    """Уникальные данные курьера; после теста удаляет созданного в тесте курьера."""
    payload = get_courier_payload()
    yield payload
    _delete_courier_by_credentials(payload)


@pytest.fixture
def registered_courier():
    """Регистрирует нового курьера через API; после теста удаляет его."""
    payload = get_courier_payload()
    response = post_create_courier(payload)
    assert response.status_code == 201, (
        f'Не удалось подготовить данные: курьер не создан, '
        f'код {response.status_code}, тело: {response.text}'
    )
    yield payload
    _delete_courier_by_credentials(payload)

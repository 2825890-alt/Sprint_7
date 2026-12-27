import allure
import pytest

from utils.api import post_create_courier
from utils.data import generate_random_string, get_courier_payload


@allure.feature('Курьер')
@allure.story('Создание курьера')
class TestCreateCourier:
    """Проверки POST /api/v1/courier (документация: «Создание курьера»)."""

    @allure.title('Создание курьера: успешный запрос возвращает "ok": true')
    @allure.severity(allure.severity_level.BLOCKER)
    def test_create_courier_success(self, courier_with_cleanup):
        response = post_create_courier(courier_with_cleanup)

        assert response.status_code == 201, (
            f'Ожидался 201, получен {response.status_code}: {response.text}'
        )
        assert response.json().get('ok') is True

    @allure.title('Нельзя создать двух одинаковых курьеров: ответ 409')
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_identical_courier_conflict(self, registered_courier):
        response = post_create_courier(registered_courier)

        assert response.status_code == 409
        assert 'логин уже используется' in response.json().get('message', '')

    @allure.title('Создание с уже занятым логином: ответ 409')
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_courier_with_taken_login(self, registered_courier):
        payload = {
            'login': registered_courier['login'],
            'password': generate_random_string(10),
            'firstName': generate_random_string(10),
        }
        response = post_create_courier(payload)

        assert response.status_code == 409
        assert 'логин уже используется' in response.json().get('message', '')

    @allure.title('Создание курьера без обязательного поля {missing_field}: ответ 400')
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.parametrize('missing_field', [
        'login',
        'password',
        pytest.param(
            'firstName',
            marks=pytest.mark.xfail(
                reason='БАГ BUG-001 (BUG-REPORT.md): стенд создаёт курьера без поля '
                       'firstName — 201 вместо 400, хотя в документации поле обязательное',
            ),
        ),
    ])
    def test_create_courier_without_required_field(self, missing_field):
        payload = get_courier_payload()
        del payload[missing_field]
        response = post_create_courier(payload)

        assert response.status_code == 400
        assert response.json().get('message') == 'Недостаточно данных для создания учетной записи'

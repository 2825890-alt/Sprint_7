import allure
import pytest

from utils.api import post_login_courier
from utils.data import generate_random_string


@allure.feature('Курьер')
@allure.story('Логин курьера')
class TestCourierLogin:
    """Проверки POST /api/v1/courier/login (документация: «Логин курьера в системе»)."""

    @allure.title('Курьер может авторизоваться: ответ 200 и id в теле')
    @allure.severity(allure.severity_level.BLOCKER)
    def test_login_returns_id(self, registered_courier):
        payload = {
            'login': registered_courier['login'],
            'password': registered_courier['password'],
        }
        response = post_login_courier(payload)

        assert response.status_code == 200
        body = response.json()
        assert isinstance(body.get('id'), int), f'id должен быть числом, получено: {body}'
        assert body['id'] > 0

    @allure.title('Логин без обязательного поля {missing_field}: ответ 400')
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.parametrize('missing_field', ['login', 'password'])
    def test_login_without_required_field(self, missing_field, courier_payload):
        payload = {
            'login': courier_payload['login'],
            'password': courier_payload['password'],
        }
        del payload[missing_field]
        response = post_login_courier(payload)

        assert response.status_code == 400
        assert response.json().get('message') == 'Недостаточно данных для входа'

    @allure.title('Логин с неверным паролем: ответ 404 «Учетная запись не найдена»')
    @allure.severity(allure.severity_level.CRITICAL)
    def test_login_with_wrong_password(self, registered_courier):
        payload = {
            'login': registered_courier['login'],
            'password': generate_random_string(10),
        }
        response = post_login_courier(payload)

        assert response.status_code == 404
        assert response.json().get('message') == 'Учетная запись не найдена'

    @allure.title('Логин под несуществующим пользователем: ответ 404')
    @allure.severity(allure.severity_level.CRITICAL)
    def test_login_as_nonexistent_user(self, courier_payload):
        payload = {
            'login': courier_payload['login'],
            'password': courier_payload['password'],
        }
        response = post_login_courier(payload)

        assert response.status_code == 404
        assert response.json().get('message') == 'Учетная запись не найдена'

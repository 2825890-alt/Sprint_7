import allure
import pytest

from utils.api import post_create_order
from utils.data import get_order_payload


COLOR_VARIANTS = [
    pytest.param(['BLACK'], id='one_color_black'),
    pytest.param(['GREY'], id='one_color_grey'),
    pytest.param(['BLACK', 'GREY'], id='both_colors'),
    pytest.param([], id='empty_color_list'),
    pytest.param(None, id='no_color_field'),
]


@allure.feature('Заказы')
@allure.story('Создание заказа')
class TestCreateOrder:
    """Проверки POST /api/v1/orders (документация: «Создание заказа»)."""

    @allure.title('Создание заказа с цветами {colors}: ответ 201, в теле есть track')
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.parametrize('colors', COLOR_VARIANTS)
    def test_create_order_with_colors(self, colors):
        payload = get_order_payload(colors)
        response = post_create_order(payload)

        assert response.status_code == 201, (
            f'Ожидался 201, получен {response.status_code}: {response.text}'
        )
        body = response.json()
        assert 'track' in body
        assert isinstance(body['track'], int) and body['track'] > 0

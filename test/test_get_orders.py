import allure

from utils.api import get_orders


@allure.feature('Заказы')
@allure.story('Получение списка заказов')
class TestGetOrders:
    """Проверки GET /api/v1/orders (документация: «Получение списка заказов»)."""

    @allure.title('Список заказов: ответ 200, orders — непустой список')
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_orders_returns_list(self):
        response = get_orders()

        assert response.status_code == 200
        body = response.json()
        assert isinstance(body.get('orders'), list), f'orders должен быть списком: {body}'
        assert len(body.get('orders', [])) > 0, 'Список заказов пуст'

    @allure.title('Список заказов с параметрами limit и page: ответ 200, размер ограничен лимитом')
    @allure.severity(allure.severity_level.NORMAL)
    def test_get_orders_with_pagination(self):
        response = get_orders(params={'limit': 5, 'page': 0})

        assert response.status_code == 200
        body = response.json()
        assert 'pageInfo' in body
        assert len(body.get('orders', [])) <= 5, (
            f'Ожидалось не более 5 заказов, получено: {len(body.get("orders", []))}'
        )

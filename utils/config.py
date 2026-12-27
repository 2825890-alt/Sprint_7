# Эндпоинты учебного сервиса «Самокат» (документация: BASE_URL + '/docs/')
BASE_URL = 'https://qa-scooter.education-services.ru'

# Курьер
COURIER_URL = f'{BASE_URL}/api/v1/courier'  # POST — создание курьера
COURIER_LOGIN_URL = f'{BASE_URL}/api/v1/courier/login'  # POST — логин курьера
COURIER_DELETE_URL = f'{BASE_URL}/api/v1/courier'  # DELETE — удаление по id: /api/v1/courier/{id}

# Заказы
ORDERS_URL = f'{BASE_URL}/api/v1/orders'  # POST — создание заказа, GET — список заказов

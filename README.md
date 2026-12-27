# Sprint 7 — API-тесты учебного сервиса «Самокат»

Сервис: https://qa-scooter.education-services.ru/
Документация API: https://qa-scooter.education-services.ru/docs/
Стек: Python, Requests, Pytest, Allure (allure-pytest).

## Структура проекта

| Папка / файл | Назначение |
|---|---|
| `test/` | автотесты: один модуль — одна ручка API |
| `utils/config.py` | базовый URL и адреса ручек |
| `utils/data.py` | генерация тестовых данных (уникальные логины, payload заказа) |
| `utils/api.py` | REST-клиент: все HTTP-запросы к сервису собраны здесь |
| `conftest.py` | фикстуры: подготовка курьера до теста и удаление после теста |
| `BUG-REPORT.md` | найденные расхождения документации и поведения сервиса |
| `requirements.txt` | зависимости |
| `pytest.ini` | конфигурация pytest |

## Покрываемые проверки

### Создание курьера — POST /api/v1/courier

- курьера можно создать — ответ 201 и `{"ok": true}`;
- нельзя создать двух одинаковых курьеров — ответ 409 («Этот логин уже используется»);
- создание с уже занятым логином (другие пароль и имя) — ответ 409;
- запрос без любого обязательного поля (`login`, `password`, `firstName`) —
  ответ 400 («Недостаточно данных для создания учетной записи»).

### Логин курьера — POST /api/v1/courier/login

- успешный логин — ответ 200 и `id` в теле ответа;
- запрос без обязательного поля (`login` или `password`) — ответ 400
  («Недостаточно данных для входа»);
- логин с неверным паролем — ответ 404 («Учетная запись не найдена»);
- логин под несуществующим пользователем — ответ 404.

### Создание заказа — POST /api/v1/orders (параметризация по цветам)

- один цвет `["BLACK"]`; один цвет `["GREY"]`; оба цвета `["BLACK", "GREY"]`;
- без цвета: пустой список `[]` и payload без ключа `color`;
- в теле успешного ответа — `track`.

### Список заказов — GET /api/v1/orders

- ответ 200, в теле ответа — ключ `orders` со списком заказов;
- дополнительно: параметры пагинации `limit` / `page`.

## Подготовка окружения

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

Для генерации отчёта нужен Allure Commandline (например, `brew install allure`).

## Запуск тестов

```bash
.venv/bin/python -m pytest -v --alluredir=allure-results
```

## Отчёт Allure

```bash
# разовый просмотр отчёта:
allure serve allure-results

# статический отчёт, пригодный для коммита (создаст allure-report/index.html):
allure generate --single-file allure-results -o allure-report
```

`allure-results/` (сырые json-результаты прогона) в `.gitignore` — коммитится
только сам отчёт `allure-report/`.

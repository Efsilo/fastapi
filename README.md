# REST API для объявлений купли/продажи

## Описание

REST API сервис для управления объявлениями купли/продажи. Реализованы все CRUD операции с асинхронной базой данных SQLite.

## Технологии

- Python 3.11
- FastAPI
- SQLAlchemy (асинхронный)
- SQLite (aiosqlite)
- Docker
- Uvicorn

## Установка и запуск

### Локальный запуск

```bash
# 1. Клонировать репозиторий
git clone <ссылка на репозиторий>
cd fastapi_project

# 2. Создать виртуальное окружение
python -m venv venv

# 3. Активировать окружение
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# 4. Установить зависимости
pip install -r requirements.txt

# 5. Запустить сервер
uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload


# REST API для объявлений купли/продажи

## Описание

REST API сервис для управления объявлениями купли/продажи. Реализованы все CRUD операции с асинхронной базой данных SQLite.

## Технологии

- Python 3.11
- FastAPI
- SQLAlchemy (асинхронный)
- SQLite (aiosqlite)
- Docker
- Uvicorn

## Установка и запуск

### Локальный запуск

```bash
# 1. Клонировать репозиторий
git clone <ссылка на репозиторий>
cd fastapi_project

# 2. Создать виртуальное окружение
python -m venv venv

# 3. Активировать окружение
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# 4. Установить зависимости
pip install -r requirements.txt

# 5. Запустить сервер
uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload


# REST API для объявлений купли/продажи

## Описание

REST API сервис для управления объявлениями купли/продажи. Реализованы все CRUD операции с асинхронной базой данных SQLite.

## Технологии

- Python 3.11
- FastAPI
- SQLAlchemy (асинхронный)
- SQLite (aiosqlite)
- Docker
- Uvicorn

## Установка и запуск

### Локальный запуск

```bash
# 1. Клонировать репозиторий
git clone <ссылка на репозиторий>
cd fastapi_project

# 2. Создать виртуальное окружение
python -m venv venv

# 3. Активировать окружение
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# 4. Установить зависимости
pip install -r requirements.txt

# 5. Запустить сервер
uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

Запуск через Docker

```bash
# 1. Собрать образ
docker build -t fastapi-ads .

# 2. Запустить контейнер
docker run -p 8000:8000 fastapi-ads
```

API Endpoints

Метод URL Описание Статус
POST /advertisement Создать объявление 201
GET /advertisement/{id} Получить объявление по ID 200 / 404
PATCH /advertisement/{id} Обновить объявление 200 / 404
DELETE /advertisement/{id} Удалить объявление 204 / 404
GET /advertisement?{params} Поиск по полям 200
GET / Документация API 200

Формат объявления

```json
{
  "id": "uuid",
  "title": "Ноутбук Dell XPS",
  "description": "Отличное состояние, 32GB RAM",
  "price": 120000,
  "author": "Алексей",
  "created_at": "2026-04-26T12:00:00"
}
```

Примеры запросов

Создать объявление

```bash
curl -X POST http://localhost:8000/advertisement \
  -H "Content-Type: application/json" \
  -d '{"title":"iPhone 15 Pro","description":"Отличное состояние","price":85000,"author":"Анна"}'
```

Получить объявление по ID

```bash
curl http://localhost:8000/advertisement/550e8400-e29b-41d4-a716-446655440000
```

Поиск объявлений

```bash
curl "http://localhost:8000/advertisement?title=iPhone&price_min=50000&price_max=100000"
```

Обновить объявление

```bash
curl -X PATCH http://localhost:8000/advertisement/550e8400-e29b-41d4-a716-446655440000 \
  -H "Content-Type: application/json" \
  -d '{"price":80000}'
```

Удалить объявление

```bash
curl -X DELETE http://localhost:8000/advertisement/550e8400-e29b-41d4-a716-446655440000
```

Параметры поиска

Параметр Тип Описание
title string Поиск по заголовку (частичное совпадение)
description string Поиск по описанию (частичное совпадение)
price_min float Минимальная цена
price_max float Максимальная цена
author string Поиск по автору (частичное совпадение)

Документация API

После запуска сервера документация доступна по адресу:

· Swagger UI: http://localhost:8000/docs
· ReDoc: http://localhost:8000/redoc

Структура проекта

```
fastapi_project/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── models.py
│   ├── schemas.py
│   ├── database.py
│   └── routes.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
└── README.md
```

Коды ответов
```
Код Описание
201 Created — объявление создано
200 OK — успешный запрос
204 No Content — успешное удаление
404 Not Found — объявление не найдено
500 Internal Server Error — ошибка сервера
```
Автор

Алексеев Федор


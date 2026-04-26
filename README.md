# REST API для объявлений купли/продажи

## Технологии
- Python 3.11
- FastAPI
- SQLAlchemy (асинхронный)
- SQLite
- Docker

## Запуск

### Локально
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

Docker

```bash
docker build -t fastapi-ads .
docker run -p 8000:8000 fastapi-ads
```

API Endpoints

Метод URL Описание
POST /advertisement Создать
GET /advertisement/{id} Получить по ID
PATCH /advertisement/{id} Обновить
DELETE /advertisement/{id} Удалить
GET /advertisement Поиск + пагинация

Параметры поиска

Параметр Тип Описание
title string Частичное совпадение (регистронезависимо)
description string Частичное совпадение
price_min float Минимальная цена
price_max float Максимальная цена
author string Частичное совпадение
skip int Количество пропускаемых записей
limit int Максимум записей (по умолчанию 100)

Примеры

```bash
curl -X POST http://localhost:8000/advertisement -H "Content-Type: application/json" -d '{"title":"iPhone","description":"Отличное состояние","price":85000,"author":"Анна"}'

curl "http://localhost:8000/advertisement?title=iphone&price_min=50000&skip=0&limit=10"

curl -X PATCH http://localhost:8000/advertisement/{id} -H "Content-Type: application/json" -d '{"price":80000}'

curl -X DELETE http://localhost:8000/advertisement/{id}
```

Документация

· Swagger UI: http://localhost:8000/docs

---
Автор

Алексеев Федор


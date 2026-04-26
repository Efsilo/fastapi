from fastapi import FastAPI
from app.routes import router
from app.database import engine
from app.models import Base

app = FastAPI(title="Объявления API", description="REST API для объявлений купли/продажи")

@app.on_event("startup")
async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

app.include_router(router)

@app.get("/")
async def root():
    return {
        "message": "REST API для объявлений купли/продажи",
        "endpoints": {
            "POST /advertisement": "Создать объявление",
            "GET /advertisement/{id}": "Получить объявление по ID",
            "PATCH /advertisement/{id}": "Обновить объявление",
            "DELETE /advertisement/{id}": "Удалить объявление",
            "GET /advertisement?{query_string}": "Поиск по полям"
        }
    }
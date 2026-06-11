import sys
import os
import uvicorn  # Добавили этот важный импорт, чтобы uvicorn.run работал!

base_dir = os.path.dirname(os.path.abspath(__file__))
if base_dir not in sys.path:
    sys.path.append(base_dir)
os.environ["PYTHONPATH"] = base_dir
from fastapi import FastAPI
from mysite.database.db import engine, Base

from mysite.api.auth import router as auth_router
from mysite.api.tour import router as tour_router
from mysite.api.blog import router as blog_router
from mysite.api.gallery import router as gallery_router
from mysite.api.newsletter import router as newsletter_router

app = FastAPI(
    title="Mountain Project Enterprise API",
    description="Модульный бэкенд для проекта 'Горы'. Разделен на 5 независимых контроллеров.",
    version="3.0.0"
)



# Подключаем каждый роутер отдельно
app.include_router(auth_router, prefix="/api")
app.include_router(tour_router, prefix="/api")
app.include_router(blog_router, prefix="/api")
app.include_router(gallery_router, prefix="/api")
app.include_router(newsletter_router, prefix="/api")



# Точка входа для запуска
if __name__ == "__main__":

    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)

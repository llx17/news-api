from celery import Celery
from app.core.config import settings

celery = Celery(
    "news_tasks",
    broker=settings.CELERY_BROKER_URL,
    backend=settings.CELERY_RESULT_BACKEND,
    include=["app.celery.tasks"]
)

celery.conf.beat_schedule = {
    "fetch-news-every-minute": {
        "task": "app.celery.tasks.fetch_and_store_news",
        "schedule": 20.0,
    },
}

celery.conf.timezone = "Asia/Kolkata"
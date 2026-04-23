from app.celery.app import celery
from app.db.session import SessionLocal
from app.services.fetch_news import fetch_news
from app.services.crud import create_article
import logging

logger = logging.getLogger(__name__)

@celery.task
def fetch_and_store_news():
    db = SessionLocal()
    try:
        articles = fetch_news()
        for article in articles:
            if article.get("url"):
                create_article(db, article)
        return f"Stored {len(articles)} articles"
    finally:
        db.close()
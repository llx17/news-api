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

@celery.task
def delete_ids_div_5():
    db = SessionLocal()
    try:
        from app.models.article import Article
        rows = db.query(Article).filter(Article.id % 5 == 0)
        count = rows.count()
        rows.delete(synchronize_session=False)
        db.commit()
        return f"{count} articles deleted."
    except Exception as e:
        db.rollback()
    finally:
        db.close()
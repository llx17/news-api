import logging
from app.core.logging import setup_logging
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from app.db.session import engine, get_db
from app.db.base import Base
from app.core.config import settings
from app.services.crud import get_articles
from app.schemas.article_response import ArticleResponse
from contextlib import asynccontextmanager
from app.models.article import Article
from app.celery.tasks import delete_ids_div_5

setup_logging()
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting application...")
    Base.metadata.create_all(bind=engine)
    logger.info("Database tables created/verified successfully.")
    yield
    engine.dispose()
    logger.info("Shutting down application...")

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    lifespan=lifespan,
)

@app.get("/health")
def health():
    return {"message": "News Fetcher API is running"}

@app.get("/articles", response_model=list[ArticleResponse])
def list_articles(db: Session = Depends(get_db)):
    return get_articles(db)
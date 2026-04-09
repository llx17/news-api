import logging
from sqlalchemy.orm import Session
from app.models.article import Article

# Use a structured logger name
logger = logging.getLogger(__name__)

def create_article(db: Session, article_data: dict):
    url = article_data.get("url")
    
    logger.debug(f"Checking existence of article with URL: {url}")
    
    existing = db.query(Article).filter(Article.url == url).first()
    if existing:
        logger.info(f"Article already exists in database (ID: {existing.id}). Skipping creation.")
        return existing

    try:
        article = Article(
            title=article_data.get("title"),
            description=article_data.get("description"),
            url=url,
            source=article_data.get("source"),
            published_at=article_data.get("published_at"),
        )
        
        db.add(article)
        db.commit()
        db.refresh(article)
        
        logger.info(f"Successfully created new article: {article.title} (ID: {article.id})")
        return article

    except Exception as e:
        db.rollback()
        logger.error(f"Failed to create article for URL {url}. Error: {str(e)}", exc_info=True)
        raise

def get_articles(db: Session):
    logger.debug("Fetching all articles from database, ordered by ID descending.")
    try:
        articles = db.query(Article).order_by(Article.id.desc()).all()
        logger.info(f"Retrieved {len(articles)} articles from the database.")
        return articles
    except Exception as e:
        logger.error(f"Error retrieving articles: {str(e)}")
        return []
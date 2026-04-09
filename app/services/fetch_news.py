import logging, requests
from app.core.config import settings

logger = logging.getLogger(__name__)

def fetch_news():
    url = "https://newsapi.org/v2/top-headlines"
    params = {
        "country": "us",
        "apiKey": settings.NEWS_API_KEY
    }
    
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()
        raw_articles = data.get("articles", [])
        logger.info(f"Successfully received {len(raw_articles)} raw articles from NewsAPI")

        articles = []
        for item in raw_articles:
            articles.append({
                "title": item.get("title"),
                "description": item.get("description"),
                "url": item.get("url"),
                "source": item.get("source", {}).get("name"),
                "published_at": item.get("publishedAt"),
            })

        return articles
    
    except Exception as e:
        logger.error(f"Unexpected error in fetch_news: {str(e)}", exc_info=True)
        return []
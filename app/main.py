from fastapi import FastAPI
from app.config import settings
import requests

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
)

@app.get("/health")
def health():
    return {"message": "News Fetcher API is running"}


@app.get("/get-data")
def fetch_news():
    url = "https://newsapi.org/v2/top-headlines"
    params = {
        "country": "us",
        "apiKey": settings.NEWS_API_KEY
    }

    response = requests.get(url, params=params)
    response.raise_for_status()
    data = response.json()

    articles = []
    for item in data.get("articles", []):
        articles.append({
            "title": item.get("title"),
            "description": item.get("description"),
            "url": item.get("url"),
            "source": item.get("source", {}).get("name"),
            "published_at": item.get("publishedAt"),
        })

    return articles
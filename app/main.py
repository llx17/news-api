from fastapi import FastAPI
import os

app = FastAPI(title="News Fetcher API")

@app.get("/health")
def health():
    print(os.getenv("CELERY_BROKER_URL"))
    return {"message": "News Fetcher API is running"}
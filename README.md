# News Fetcher API

A FastAPI-based REST API for fetching and managing news articles. The application uses Celery for async task processing and SQLAlchemy for database operations.

## Features

- **Health Check Endpoint** - Monitor API status at `/health`
- **FastAPI Framework** - Modern, fast web framework with automatic API documentation
- **Async Task Queue** - Celery integration with Redis for background tasks
- **Database Support** - SQLAlchemy ORM with MySQL support

## Tech Stack

- **FastAPI** 0.115.6 - Web framework
- **Uvicorn** 0.35.0 - ASGI server
- **Celery** 5.4.0 - Distributed task queue
- **Redis** 5.2.1 - Message broker
- **SQLAlchemy** 2.0.36 - ORM
- **PyMySQL** 1.1.1 - MySQL driver
- **python-dotenv** 1.0.1 - Environment configuration

## Prerequisites

- Python 3.14+
- MySQL database
- Redis server
- News API key

## Setup & Installation

### Local Development

1. **Clone and navigate to the project:**
   ```bash
   cd news-api
   ```

2. **Create and activate virtual environment:**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # On Windows
   # source venv/bin/activate  # On macOS/Linux
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables:**
   Create a `.env` file in the root directory with:
   ```
   DATABASE_URL=mysql+pymysql://user:password@localhost/news_db
   NEWS_API_KEY=your_news_api_key
   CELERY_BROKER_URL=redis://localhost:6379/0
   CELERY_RESULT_BACKEND=redis://localhost:6379/0
   ```

5. **Run the application:**
   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

   The API will be available at `http://localhost:8000`
   - API docs: `http://localhost:8000/docs`

### Docker

1. **Build the image:**
   ```bash
   docker build -t news-api .
   ```

2. **Run the container:**
   ```bash
   docker run -p 8000:8000 --name news-api news-api
   ```

3. **Stop the container:**
   ```bash
   docker stop news-api
   ```

4. **Restart the container:**
   ```bash
   docker start -a news-api
   ```

## API Endpoints

- `GET /health` - Health check endpoint
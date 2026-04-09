from pydantic import BaseModel

class ArticleResponse(BaseModel):
    id: int
    title: str
    description: str | None = None
    url: str
    source: str | None = None
    published_at: str | None = None

    class Config:
        from_attributes = True
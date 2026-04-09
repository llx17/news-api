from sqlalchemy import Column, Integer, String, Text
from app.db.base import Base

class Article(Base):
    __tablename__ = "articles"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(500), nullable=False)
    description = Column(Text, nullable=True)
    url = Column(String(500), unique=True, nullable=False)
    source = Column(String(255), nullable=True)
    published_at = Column(String(100), nullable=True)
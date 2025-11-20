from sqlalchemy import Column, Integer, String, DateTime,Text,Boolean, func
from db import Base


class NewsArticle(Base):
    __tablename__ = "NewsArticle"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    source = Column(String, nullable=True)
    author = Column(String, nullable=True)
    url = Column(String, nullable=False)
    image_url = Column(String, nullable=True)
    published_at = Column(DateTime, nullable=True)
    category = Column(String, nullable=True)
    content = Column(String, nullable=True)
    complete_content = Column(Text, nullable=True)
    ingested_ts = Column(DateTime(timezone=True), server_default=func.now())
    api_source = Column(String, nullable=False)
    embedding = Column(Text)
    is_embedded = Column(Boolean, default=False)

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "source": self.source,
            "author": self.author,
            "url": self.url,
            "category": self.category,
            "content": self.content,
            "complete_content": self.complete_content,
            "ingested_ts": self.ingested_ts
        }
    
    def serialize(self):
        return {
            "id": self.id,
            "title": self.title,
            "source": self.source,
            "author": self.author,
            "url": self.url,
            "image_url": self.image_url,
            "published_at": self.published_at.isoformat() if self.published_at else None,
            "category": self.category,
            "content": self.content,
        }


class FeedRequestLog(Base):
    __tablename__ = "FeedRequestLog"

    id = Column(Integer, primary_key=True, index=True)
    request_time = Column(DateTime(timezone=True), server_default=func.now())
    status_code = Column(Integer, nullable=False)
    api_used = Column(String, nullable=False)
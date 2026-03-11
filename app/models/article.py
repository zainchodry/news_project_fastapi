from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from app.database import Base


class Article(Base):

    __tablename__ = "articles"

    id = Column(Integer, primary_key=True)

    title = Column(String)

    slug = Column(String, unique=True, index=True)

    content = Column(Text)

    status = Column(String, default="pending")

    created_at = Column(
        DateTime,
        default=lambda: datetime.now(timezone.utc)
    )

    updated_at = Column(
        DateTime,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc)
    )

    author_id = Column(
        Integer,
        ForeignKey("users.id")
    )

    category_id = Column(
        Integer,
        ForeignKey("categories.id")
    )

    author = relationship(
        "User",
        back_populates="articles"
    )

    category = relationship(
        "Category",
        back_populates="articles"
    )

    comments = relationship(
        "Comment",
        back_populates="article",
        cascade="all, delete-orphan"
    )

    reactions = relationship(
        "Reaction",
        back_populates="article",
        cascade="all, delete-orphan"
    )

    bookmarks = relationship(
        "Bookmark",
        back_populates="article",
        cascade="all, delete-orphan"
    )
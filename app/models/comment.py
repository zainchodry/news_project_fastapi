from sqlalchemy import Column, Integer, Text, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base


class Comment(Base):

    __tablename__ = "comments"

    id = Column(Integer, primary_key=True)

    content = Column(Text)

    user_id = Column(
        Integer,
        ForeignKey("users.id")
    )

    article_id = Column(
        Integer,
        ForeignKey("articles.id")
    )

    parent_id = Column(
        Integer,
        ForeignKey("comments.id"),
        nullable=True
    )

    user = relationship(
        "User",
        back_populates="comments"
    )

    article = relationship(
        "Article",
        back_populates="comments"
    )
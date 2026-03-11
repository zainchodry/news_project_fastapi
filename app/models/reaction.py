from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base


class Reaction(Base):

    __tablename__ = "reactions"

    id = Column(Integer, primary_key=True)

    reaction_type = Column(String)

    user_id = Column(
        Integer,
        ForeignKey("users.id")
    )

    article_id = Column(
        Integer,
        ForeignKey("articles.id")
    )

    user = relationship(
        "User",
        back_populates="reactions"
    )

    article = relationship(
        "Article",
        back_populates="reactions"
    )
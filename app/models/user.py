from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.orm import relationship
from app.database import Base


class User(Base):

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    username = Column(String, unique=True, index=True)

    email = Column(String, unique=True, index=True)

    password = Column(String)

    role = Column(String, default="reader")

    is_active = Column(Boolean, default=True)

    profile = relationship(
        "Profile",
        back_populates="user",
        uselist=False,
        cascade="all, delete-orphan"
    )

    articles = relationship(
        "Article",
        back_populates="author"
    )

    comments = relationship(
        "Comment",
        back_populates="user"
    )

    reactions = relationship(
        "Reaction",
        back_populates="user"
    )

    bookmarks = relationship(
        "Bookmark",
        back_populates="user"
    )
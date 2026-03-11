from pydantic import BaseModel, ConfigDict
from datetime import datetime


class ArticleCreate(BaseModel):

    title: str
    content: str
    category_id: int


class ArticleUpdate(BaseModel):

    title: str | None = None
    content: str | None = None
    category_id: int | None = None


class ArticleResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    slug: str
    content: str
    status: str
    author_id: int
    category_id: int
    created_at: datetime | None = None
    updated_at: datetime | None = None
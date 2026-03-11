from pydantic import BaseModel, ConfigDict


class CommentCreate(BaseModel):

    content: str
    article_id: int
    parent_id: int | None = None


class CommentUpdate(BaseModel):

    content: str


class CommentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    content: str
    user_id: int
    article_id: int
    parent_id: int | None
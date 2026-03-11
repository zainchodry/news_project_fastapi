from pydantic import BaseModel, ConfigDict


class ReactionCreate(BaseModel):

    article_id: int
    reaction_type: str


class ReactionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    article_id: int
    reaction_type: str
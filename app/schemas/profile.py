from pydantic import BaseModel, ConfigDict


class ProfileBase(BaseModel):

    bio: str | None = None
    avatar: str | None = None
    website: str | None = None


class ProfileCreate(ProfileBase):
    pass


class ProfileUpdate(ProfileBase):
    pass


class ProfileResponse(ProfileBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
from pydantic import BaseModel, ConfigDict
from datetime import datetime


class NotificationCreate(BaseModel):

    receiver_id: int
    message: str


class NotificationResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    sender_id: int
    receiver_id: int
    message: str
    is_read: bool
    created_at: datetime | None = None
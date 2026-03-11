from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.models.notification import Notification
from app.schemas.notification import NotificationResponse
from app.utils.dependencies import DbDep, CurrentUserDep

router = APIRouter(prefix="/notifications", tags=["Notifications"])


@router.get("/", response_model=list[NotificationResponse])
def my_notifications(db: DbDep, user: CurrentUserDep):
    return (
        db.query(Notification)
        .filter(Notification.receiver_id == user.id)
        .order_by(Notification.created_at.desc())
        .all()
    )


@router.get("/unread-count")
def unread_count(db: DbDep, user: CurrentUserDep):
    count = (
        db.query(Notification)
        .filter(
            Notification.receiver_id == user.id,
            Notification.is_read == False,
        )
        .count()
    )
    return {"unread_count": count}


@router.put("/read/{notification_id}")
def mark_read(
    notification_id: int,
    db: DbDep,
    user: CurrentUserDep,
):
    notification = db.query(Notification).filter(
        Notification.id == notification_id,
        Notification.receiver_id == user.id,
    ).first()

    if not notification:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Notification not found")

    notification.is_read = True
    db.commit()

    return {"message": "Notification marked as read"}


@router.put("/read-all")
def mark_all_read(db: DbDep, user: CurrentUserDep):
    db.query(Notification).filter(
        Notification.receiver_id == user.id,
        Notification.is_read == False,
    ).update({"is_read": True})
    db.commit()
    return {"message": "All notifications marked as read"}


@router.delete("/{notification_id}")
def delete_notification(
    notification_id: int,
    db: DbDep,
    user: CurrentUserDep,
):
    notification = db.query(Notification).filter(
        Notification.id == notification_id,
        Notification.receiver_id == user.id,
    ).first()

    if not notification:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Notification not found")

    db.delete(notification)
    db.commit()

    return {"message": "Notification deleted"}
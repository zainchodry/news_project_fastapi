from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.models.profile import Profile
from app.schemas.profile import ProfileUpdate, ProfileResponse
from app.utils.dependencies import DbDep, CurrentUserDep

router = APIRouter(prefix="/profiles", tags=["Profiles"])


@router.get("/me", response_model=ProfileResponse)
def my_profile(db: DbDep, user: CurrentUserDep):
    profile = db.query(Profile).filter(Profile.user_id == user.id).first()
    if not profile:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Profile not found")
    return profile


@router.put("/update", response_model=ProfileResponse)
def update_profile(
    data: ProfileUpdate,
    db: DbDep,
    user: CurrentUserDep,
):
    profile = db.query(Profile).filter(Profile.user_id == user.id).first()
    if not profile:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Profile not found")

    if data.bio is not None:
        profile.bio = data.bio
    if data.website is not None:
        profile.website = data.website
    if data.avatar is not None:
        profile.avatar = data.avatar

    db.commit()
    db.refresh(profile)

    return profile

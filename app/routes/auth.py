from typing import Annotated, Any

from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session

from app.models.user import User
from app.models.profile import Profile
from app.schemas.user import UserCreate, UserResponse, RegisterResponse
from app.schemas.auth import LoginSchema, TokenSchema
from app.database import get_db
from app.utils.dependencies import hash_password, verify_password, create_access_token, DbDep

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/register", response_model=RegisterResponse)
def register(user: UserCreate, db: DbDep) -> Any:
    existing = db.query(User).filter(
        (User.email == user.email) | (User.username == user.username)
    ).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email or username already exists",
        )

    new_user = User(
        username=user.username,
        email=user.email,
        password=hash_password(user.password),
        role=user.role,
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    profile = Profile(
        user_id=new_user.id,
        bio="",
        avatar=None,
        website=None,
    )
    db.add(profile)
    db.commit()

    return {"message": "User registered successfully", "user_id": new_user.id}


@router.post("/login", response_model=TokenSchema)
def login(user: LoginSchema, db: DbDep) -> Any:
    existing = db.query(User).filter(User.email == user.email).first()

    if not existing or not verify_password(user.password, existing.password):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid email or password",
        )

    token = create_access_token({"sub": existing.email})
    return {"access_token": token, "token_type": "bearer"}

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.models.bookmark import Bookmark
from app.models.article import Article
from app.schemas.bookmark import BookmarkCreate, BookmarkResponse
from app.utils.dependencies import DbDep, CurrentUserDep, reader_required

router = APIRouter(prefix="/bookmarks", tags=["Bookmarks"])


@router.post("/", response_model=BookmarkResponse)
def save_article(
    data: BookmarkCreate,
    db: DbDep,
    user: Annotated[dict, Depends(reader_required)],
):
    article = db.query(Article).filter(Article.id == data.article_id).first()
    if not article:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Article not found")

    existing = db.query(Bookmark).filter(
        Bookmark.user_id == user.id,
        Bookmark.article_id == data.article_id,
    ).first()

    if existing:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "Already bookmarked")

    bookmark = Bookmark(user_id=user.id, article_id=data.article_id)
    db.add(bookmark)
    db.commit()
    db.refresh(bookmark)

    return bookmark


@router.delete("/{article_id}")
def remove_bookmark(
    article_id: int,
    db: DbDep,
    user: Annotated[dict, Depends(reader_required)],
):
    bookmark = db.query(Bookmark).filter(
        Bookmark.user_id == user.id,
        Bookmark.article_id == article_id,
    ).first()

    if not bookmark:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Bookmark not found")

    db.delete(bookmark)
    db.commit()

    return {"message": "Bookmark removed"}


@router.get("/", response_model=list[BookmarkResponse])
def my_bookmarks(
    db: DbDep,
    user: Annotated[dict, Depends(reader_required)],
):
    return db.query(Bookmark).filter(Bookmark.user_id == user.id).all()

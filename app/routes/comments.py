from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models.comment import Comment
from app.models.article import Article
from app.schemas.comment import CommentCreate, CommentUpdate, CommentResponse
from app.utils.dependencies import DbDep, CurrentUserDep, reader_required

router = APIRouter(prefix="/comments", tags=["Comments"])


@router.post("/", response_model=CommentResponse)
def create_comment(
    data: CommentCreate,
    db: DbDep,
    user: Annotated[dict, Depends(reader_required)],
):
    article = db.query(Article).filter(Article.id == data.article_id).first()
    if not article:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Article not found")

    if data.parent_id is not None:
        parent = db.get(Comment, data.parent_id)
        if not parent:
            raise HTTPException(status.HTTP_404_NOT_FOUND, "Parent comment not found")

    comment = Comment(
        content=data.content,
        article_id=data.article_id,
        parent_id=data.parent_id,
        user_id=user.id,
    )

    db.add(comment)
    db.commit()
    db.refresh(comment)

    return comment


@router.get("/article/{article_id}", response_model=list[CommentResponse])
def get_article_comments(article_id: int, db: DbDep):
    return db.query(Comment).filter(Comment.article_id == article_id).all()


@router.get("/count/{article_id}")
def comment_count(article_id: int, db: DbDep):
    total = db.query(func.count(Comment.id)).filter(
        Comment.article_id == article_id
    ).scalar()
    return {"total_comments": total}


@router.put("/{comment_id}", response_model=CommentResponse)
def update_comment(
    comment_id: int,
    data: CommentUpdate,
    db: DbDep,
    user: CurrentUserDep,
):
    comment = db.get(Comment, comment_id)
    if not comment:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Comment not found")

    if comment.user_id != user.id:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Not allowed")

    comment.content = data.content
    db.commit()
    db.refresh(comment)

    return comment


@router.delete("/{comment_id}")
def delete_comment(
    comment_id: int,
    db: DbDep,
    user: CurrentUserDep,
):
    comment = db.get(Comment, comment_id)
    if not comment:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Comment not found")

    if comment.user_id != user.id and user.role != "admin":
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Not allowed")

    db.delete(comment)
    db.commit()

    return {"message": "Comment deleted"}

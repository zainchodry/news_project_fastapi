from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models.reaction import Reaction
from app.models.article import Article
from app.schemas.reaction import ReactionCreate, ReactionResponse
from app.utils.dependencies import DbDep, reader_required

router = APIRouter(prefix="/reactions", tags=["Reactions"])


@router.post("/")
def react_article(
    data: ReactionCreate,
    db: DbDep,
    user: Annotated[dict, Depends(reader_required)],
):
    article = db.query(Article).filter(Article.id == data.article_id).first()
    if not article:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Article not found")

    existing = db.query(Reaction).filter(
        Reaction.user_id == user.id,
        Reaction.article_id == data.article_id,
    ).first()

    if existing:
        existing.reaction_type = data.reaction_type
        db.commit()
        return {"message": "Reaction updated"}

    reaction = Reaction(
        user_id=user.id,
        article_id=data.article_id,
        reaction_type=data.reaction_type,
    )

    db.add(reaction)
    db.commit()

    return {"message": "Reaction added"}


@router.get("/stats/{article_id}")
def reaction_stats(article_id: int, db: DbDep):
    likes = db.query(func.count(Reaction.id)).filter(
        Reaction.article_id == article_id,
        Reaction.reaction_type == "like",
    ).scalar()

    dislikes = db.query(func.count(Reaction.id)).filter(
        Reaction.article_id == article_id,
        Reaction.reaction_type == "dislike",
    ).scalar()

    return {"likes": likes, "dislikes": dislikes}


@router.delete("/{article_id}")
def remove_reaction(
    article_id: int,
    db: DbDep,
    user: Annotated[dict, Depends(reader_required)],
):
    reaction = db.query(Reaction).filter(
        Reaction.user_id == user.id,
        Reaction.article_id == article_id,
    ).first()

    if not reaction:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Reaction not found")

    db.delete(reaction)
    db.commit()

    return {"message": "Reaction removed"}

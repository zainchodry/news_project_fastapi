from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from slugify import slugify

from app.models.article import Article
from app.models.category import Category
from app.schemas.article import ArticleCreate, ArticleUpdate, ArticleResponse
from app.utils.dependencies import (
    DbDep,
    CurrentUserDep,
    author_required,
    editor_required,
    get_current_user,
)

router = APIRouter(prefix="/articles", tags=["Articles"])


def _generate_unique_slug(title: str, db: Session) -> str:
    base_slug = slugify(title)
    slug = base_slug
    counter = 1
    while db.query(Article).filter(Article.slug == slug).first():
        slug = f"{base_slug}-{counter}"
        counter += 1
    return slug


@router.post("/", response_model=ArticleResponse)
def create_article(
    data: ArticleCreate,
    db: DbDep,
    user: Annotated[dict, Depends(author_required)],
):
    category = db.query(Category).filter(Category.id == data.category_id).first()
    if not category:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Category not found")

    article = Article(
        title=data.title,
        slug=_generate_unique_slug(data.title, db),
        content=data.content,
        category_id=data.category_id,
        author_id=user.id,
    )

    db.add(article)
    db.commit()
    db.refresh(article)

    return article


@router.get("/", response_model=list[ArticleResponse])
def list_articles(db: DbDep):
    return db.query(Article).filter(Article.status == "approved").all()


@router.get("/my-articles", response_model=list[ArticleResponse])
def my_articles(db: DbDep, user: CurrentUserDep):
    return db.query(Article).filter(Article.author_id == user.id).all()


@router.get("/pending", response_model=list[ArticleResponse])
def pending_articles(
    db: DbDep,
    user: Annotated[dict, Depends(editor_required)],
):
    return db.query(Article).filter(Article.status == "pending").all()


@router.get("/{article_id}", response_model=ArticleResponse)
def get_article(article_id: int, db: DbDep):
    article = db.get(Article, article_id)
    if not article:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Article not found")
    return article


@router.put("/{article_id}", response_model=ArticleResponse)
def update_article(
    article_id: int,
    data: ArticleUpdate,
    db: DbDep,
    user: CurrentUserDep,
):
    article = db.get(Article, article_id)
    if not article:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Article not found")

    if article.author_id != user.id and user.role not in ["editor", "admin"]:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Not allowed")

    if data.title is not None:
        article.title = data.title
        article.slug = _generate_unique_slug(data.title, db)
    if data.content is not None:
        article.content = data.content
    if data.category_id is not None:
        category = db.query(Category).filter(Category.id == data.category_id).first()
        if not category:
            raise HTTPException(status.HTTP_404_NOT_FOUND, "Category not found")
        article.category_id = data.category_id

    article.status = "pending"
    db.commit()
    db.refresh(article)

    return article


@router.delete("/{article_id}")
def delete_article(
    article_id: int,
    db: DbDep,
    user: CurrentUserDep,
):
    article = db.get(Article, article_id)
    if not article:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Article not found")

    if article.author_id != user.id and user.role not in ["admin"]:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Not allowed")

    db.delete(article)
    db.commit()

    return {"message": "Article deleted"}


@router.put("/approve/{article_id}")
def approve_article(
    article_id: int,
    db: DbDep,
    user: Annotated[dict, Depends(editor_required)],
):
    article = db.get(Article, article_id)
    if not article:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Article not found")

    article.status = "approved"
    db.commit()

    return {"message": "Article approved"}


@router.put("/reject/{article_id}")
def reject_article(
    article_id: int,
    db: DbDep,
    user: Annotated[dict, Depends(editor_required)],
):
    article = db.get(Article, article_id)
    if not article:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Article not found")

    article.status = "rejected"
    db.commit()

    return {"message": "Article rejected"}

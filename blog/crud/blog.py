from typing import List 
from fastapi import HTTPException, status, Depends
# from ..database import db
import models
from sqlalchemy.orm import Session
from routers.oauth2 import get_current_user
from schemas import BlogSchema
from models import Blog


def create(db: Session, blog: BlogSchema, current_user) -> Blog:
    new_blog = models.Blog(title=blog.title, content=blog.content, published=blog.published, user_id = current_user.user_id)
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog

# def get_all(db: Session) -> List[Blog]:
#     blogs = db.query(models.Blog).all()
#     return blogs

def get_all(db: Session, skip: int = 0, limit: int = 10) -> List[Blog]:
    blogs = db.query(models.Blog).offset(skip).limit(limit).all()
    return blogs


def get_one(db: Session, id: int) -> Blog:
    blog = db.query(models.Blog).filter(models.Blog.id == id).first()
    if not blog:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"blog with the id {id} is not available")
    return blog

def update(db: Session, id: int, current_user, update_blog: BlogSchema) -> Blog:
    user_id = current_user.user_id
    blog = db.query(models.Blog).filter(models.Blog.id == id)
    
    if not blog:
        raise HTTPException(status_code=status.HTTP_304_NOT_MODIFIED, detail=f"blog with id {id} not found")
    if blog.first().user_id != user_id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=f"blog with id {id} can't be edited by this user (not the creatore)")

    blog.update(update_blog.model_dump())
    db.commit()
    return blog.first()

def delete(db: Session, id: int, current_user) -> dict:
    deleted_blog = db.query(models.Blog).filter(models.Blog.id == id)
    user_id = current_user.user_id
    if not deleted_blog:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"blog with id {id} not found")
    if deleted_blog.first().user_id != user_id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=f"blog with id {id} can't be deleted by this user (not the creatore)")
    deleted_blog.delete(synchronize_session=False)
    db.commit()
    return {"message" : f"blog with the id: {id} is deleted sucssesfully"} 

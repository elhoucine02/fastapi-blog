"""
CRUD operations for Blog model.
Handles Create, Read, Update, Delete operations with proper authorization.
"""
from typing import List
from fastapi import HTTPException, status
from sqlalchemy.orm import Session

import models
from models import Blog
from schemas import BlogSchema
from messages import ErrorMessages, SuccessMessages


def create(db: Session, blog: BlogSchema, current_user) -> Blog:
    """Create a new blog post."""
    new_blog = models.Blog(
        title=blog.title,
        content=blog.content,
        published=blog.published,
        user_id=current_user.user_id
    )
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog


def get_all(db: Session, skip: int = 0, limit: int = 10) -> List[Blog]:
    """Get all blogs with pagination."""
    blogs = db.query(models.Blog).offset(skip).limit(limit).all()
    return blogs


def get_one(db: Session, id: int) -> Blog:
    """Get a single blog by ID."""
    blog = db.query(models.Blog).filter(models.Blog.id == id).first()
    if not blog:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=ErrorMessages.BLOG_NOT_AVAILABLE.format(id=id)
        )
    return blog


def update(db: Session, id: int, current_user, update_blog: BlogSchema) -> Blog:
    """Update a blog post. Only the creator can update."""
    user_id = current_user.user_id
    blog_query = db.query(models.Blog).filter(models.Blog.id == id)
    blog = blog_query.first()
    
    if not blog:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=ErrorMessages.BLOG_NOT_FOUND.format(id=id)
        )
    
    if blog.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=ErrorMessages.BLOG_FORBIDDEN_EDIT.format(id=id)
        )

    blog_query.update(update_blog.model_dump())
    db.commit()
    return blog_query.first()


def delete(db: Session, id: int, current_user) -> dict:
    """Delete a blog post. Only the creator can delete."""
    user_id = current_user.user_id
    blog_query = db.query(models.Blog).filter(models.Blog.id == id)
    blog = blog_query.first()
    
    if not blog:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=ErrorMessages.BLOG_NOT_FOUND.format(id=id)
        )
    
    if blog.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=ErrorMessages.BLOG_FORBIDDEN_DELETE.format(id=id)
        )
    
    blog_query.delete(synchronize_session=False)
    db.commit()
    return {"message": SuccessMessages.BLOG_DELETED.format(id=id)}

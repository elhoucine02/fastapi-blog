"""
CRUD operations for User model.
Handles user creation and retrieval.
"""
from fastapi import status, HTTPException
from sqlalchemy.orm import Session

import models
from models import User
from schemas import UserSchema
from hashing import Hash
from messages import ErrorMessages


def create(db: Session, user: UserSchema) -> User:
    """Create a new user with hashed password."""
    password = Hash.get_password_hash(user.password)
    new_user = models.User(
        username=user.username,
        email=user.email,
        password=password
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


def get(db: Session, id: int) -> User:
    """Get a user by ID."""
    user = db.query(models.User).filter(models.User.id == id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=ErrorMessages.USER_NOT_FOUND.format(id=id)
        )
    return user
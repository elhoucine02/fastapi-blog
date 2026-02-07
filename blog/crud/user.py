from fastapi import status, HTTPException
from sqlalchemy.orm import Session
import models
from hashing import Hash


def create(db: Session, user):
    password = Hash.get_password_hash(user.password)
    new_user = models.User(username=user.username, email=user.email, password=password)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

def get(db: Session, id: int):
    user = db.query(models.User).filter(models.User.id == id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"user with id {id} not found")
    return user
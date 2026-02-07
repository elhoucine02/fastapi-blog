from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from typing import Annotated
from schemas import Token
from sqlalchemy import or_
from sqlalchemy.orm import Session
from database import get_db
import models
from hashing import Hash
from JWTtoken import create_access_token
from datetime import timedelta




router = APIRouter(
    tags=["authentication"]
)


@router.post("/login")
def login(request: Annotated[OAuth2PasswordRequestForm, Depends()], db: Session= Depends(get_db)):
    user = db.query(models.User).filter(
        or_(
            models.User.email == request.username,
            models.User.username == request.username
        )
    ).first()
    if not user or not Hash.verify_password(request.password, user.password):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Invalid Credentials")
    access_token = create_access_token(
        data={"sub": user.email, "user_id": user.id}
    )
    return Token(access_token=access_token, token_type="bearer")

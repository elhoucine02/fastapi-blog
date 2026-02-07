"""
Authentication router.
Handles user login and token generation.
"""
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from typing import Annotated
from sqlalchemy import or_
from sqlalchemy.orm import Session

from database import get_db
from schemas import Token
from hashing import Hash
from JWTtoken import create_access_token
from messages import ErrorMessages
import models


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post("/login", response_model=Token)
def login(
    request: Annotated[OAuth2PasswordRequestForm, Depends()],
    db: Session = Depends(get_db)
) -> Token:
    """
    Authenticate user and return JWT token.
    Accepts email or username as the username field.
    """
    user = db.query(models.User).filter(
        or_(
            models.User.email == request.username,
            models.User.username == request.username
        )
    ).first()
    
    if not user or not Hash.verify_password(request.password, user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=ErrorMessages.INVALID_CREDENTIALS,
            headers={"WWW-Authenticate": "Bearer"}
        )
    
    access_token = create_access_token(
        data={"sub": user.email, "user_id": user.id}
    )
    return Token(access_token=access_token, token_type="bearer")

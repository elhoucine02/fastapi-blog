"""
OAuth2 configuration and authentication dependencies.
"""
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer

from JWTtoken import verifyToken
from messages import ErrorMessages


oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")


def get_current_user(token: str = Depends(oauth2_scheme)):
    """
    Dependency to get the current authenticated user from JWT token.
    Raises 401 if token is invalid.
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail=ErrorMessages.CREDENTIALS_VALIDATION_FAILED,
        headers={"WWW-Authenticate": "Bearer"},
    )
    return verifyToken(token, credentials_exception)

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from JWTtoken import verifyToken
from typing import Annotated
from schemas import UserSchema

oauth2_sheme = OAuth2PasswordBearer(tokenUrl="login")

# def get_current_user_id(token: str = Depends(oauth2_sheme)):
#     credentials_exception = HTTPException(
#         status_code=status.HTTP_401_UNAUTHORIZED,
#         detail=f"Could not validate credentials",
#         headers={"WWW-Authenticate": "Bearer"},
#     )
#     token_data = verifyToken(token, credentials_exception)
#     return token_data.id

def get_current_user(token: str = Depends(oauth2_sheme)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail=f"Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    user = verifyToken(token, credentials_exception)
    return user



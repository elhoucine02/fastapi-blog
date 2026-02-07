"""
Pydantic schemas for request/response validation.
"""
from typing import List, Optional
from pydantic import BaseModel


# ============== Blog Schemas ==============

class BlogSchema(BaseModel):
    """Schema for creating/updating a blog."""
    title: str
    content: str
    published: bool


class ShowCreator(BaseModel):
    """Schema for showing blog creator info."""
    username: str
    email: str
    
    class Config:
        from_attributes = True


class ShowBlog(BaseModel):
    """Schema for showing blog with creator."""
    title: str
    content: str
    creator: ShowCreator
    
    class Config:
        from_attributes = True


# ============== User Schemas ==============

class UserSchema(BaseModel):
    """Schema for user registration."""
    username: str
    email: str
    password: str


class UserBlogs(BaseModel):
    """Schema for user's blog list."""
    title: str
    content: str
    
    class Config:
        from_attributes = True


class ShowUser(BaseModel):
    """Schema for showing user profile."""
    username: str
    email: str
    blogs: List[UserBlogs] = []
    
    class Config:
        from_attributes = True


# ============== Auth Schemas ==============

class Login(BaseModel):
    """Schema for login request."""
    email: str
    password: str


class Token(BaseModel):
    """Schema for JWT token response."""
    access_token: str
    token_type: str


class TokenData(BaseModel):
    """Schema for decoded token data."""
    email: Optional[str] = None
    user_id: Optional[int] = None
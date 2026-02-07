from typing import List, Optional
from pydantic import BaseModel


class BlogSchema(BaseModel):
    title: str
    content: str
    published: bool

class UserBlogs(BaseModel):
    title: str
    content: str
    class Config():
        orm_mode = True

class UserSchema(BaseModel):
    username: str
    email: str
    password: str

class ShowUser(BaseModel):
    username: str
    email: str
    blogs: List[UserBlogs] = []
    class Config():
        orm_mode = True
    

class ShowCreator(BaseModel):
    username: str
    email: str

class ShowBlog(BaseModel):
    title: str
    content: str
    creator: ShowCreator
    class Config():
        orm_mode = True


class Login(BaseModel):
    email: str
    password: str

 
class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    email: str | None = None
    user_id : Optional[int] = None
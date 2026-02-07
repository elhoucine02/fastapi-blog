from typing import List
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from database import get_db
from routers.oauth2 import get_current_user

from schemas import BlogSchema, ShowBlog, UserSchema
from crud.blog import create, update, get_all, get_one, delete



router = APIRouter(
    prefix="/blog",
    tags=["blogs"]
)


@router.post("/", status_code=status.HTTP_201_CREATED)
def create_blog(blog: BlogSchema, db :Session = Depends(get_db), current_user: UserSchema = Depends(get_current_user)) -> BlogSchema:
    return create(db, blog, current_user)

@router.get("/", status_code=status.HTTP_200_OK, response_model=List[ShowBlog])
def all_blog(db = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    # print(get_current_user.email)
    return get_all(db)

@router.get("/{id}", status_code=status.HTTP_200_OK, response_model=ShowBlog)
def get_blog(id, db = Depends(get_db)):
    return get_one(db, id)

@router.put("/{id}", status_code=status.HTTP_200_OK, response_model=ShowBlog)
def update_blog(blog: BlogSchema, id = id, db = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    return update(db, id, current_user, update_blog=blog)

@router.delete("/{id}", status_code=status.HTTP_200_OK)
def destroy(id = id, db = Depends(get_db), current_user: UserSchema = Depends(get_current_user)):
    return delete(db, id, current_user)

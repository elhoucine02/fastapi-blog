from fastapi import status, Depends, APIRouter
from schemas import UserSchema, ShowUser
from database import get_db
from sqlalchemy.orm import Session
from crud.user import create, get

router = APIRouter(
    prefix="/user",
    tags=["users"]
)

@router.post("/", response_model=ShowUser, status_code=status.HTTP_201_CREATED)
def create_user(user: UserSchema,db: Session = Depends(get_db)):
    return create(db, user)


@router.get("/{id}", response_model=ShowUser,status_code=status.HTTP_200_OK)
def get_user(id = id, db: Session = Depends(get_db)):
    return get(db, id)
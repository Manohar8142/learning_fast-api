from .. import models, schemas, utils
from sqlalchemy.orm import Session
from fastapi import APIRouter, Depends, status, HTTPException, Response, FastAPI
from ..database import get_db

router = APIRouter(
    prefix="/users",
    tags= ["Users"]
)


@router.post("/", status_code=status.HTTP_201_CREATED, response_model=schemas.UserOut)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    hash_password = utils.hash(user.password)
    user.password = hash_password
    new_user = models.User(**user.dict())# This will create a new user object from the user dictionary. The ** operator is used to unpack the dictionary into keyword arguments. This is important because the User class expects keyword arguments, not a dictionary.
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.get("/{id}", response_model=schemas.UserOut)
def get_user(id: int, db: Session = Depends(get_db)): # This function will get the user with the given id from the database. If the user is not found, it will raise an HTTPException with status code 404 and a message saying that the user was not found.
    user = db.query(models.User).filter(models.User.id==id).first() # This line will query the database for the user with the given id. The filter() method is used to filter the results of the query. The first() method is used to get the first result of the query. If there are no results, it will return None.
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail = f"user with id: {id} was not found")
    return user

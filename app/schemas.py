from typing import Optional

from pydantic import BaseModel, EmailStr
from datetime import datetime
# title str, content str
class PostBase(BaseModel):
    title: str
    content: str
    published : bool = True #This is default value - called as optional field
class PostBase(BaseModel):
    title: str
    content: str
    published : bool = True #This is default value - called as optional field

class PostCreate(PostBase):
    pass


class PostUpdate(PostBase):
    pass

class Post(PostBase):
    id: int
    # title:str
    # content: str
    # published: bool
    created_at: datetime
    owner_id: int
    owner: Optional["UserOut"] = None

    class Config:
        orm_mode = True #This is used to tell pydantic that this model is used to read data from the database and not to create a new record in the database. This is important because when we read data from the database, we get an object of type sqlalchemy.orm.query.Query and not a dictionary. So, we need to tell pydantic to read data from the object and not from the dictionary.

class UserCreate(BaseModel):
    email: EmailStr
    password : str
class UserOut(BaseModel):
    id: int
    email : EmailStr
    created_at: datetime
    class Config:
        orm_mode = True

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    id: Optional[str] = None
    
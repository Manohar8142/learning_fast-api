from .. import models, schemas
from sqlalchemy.orm import Session
from fastapi import APIRouter, Depends, status, HTTPException, Response, FastAPI
from ..database import get_db
from typing import List

router = APIRouter(
    prefix="/posts",
    tags= ["Posts"]

)

@router.get("/",response_model=List[schemas.Post])
def get_posts(db: Session = Depends(get_db)):
    # cursor.execute("""SELECT * FROM posts """)
    # posts =cursor.fetchall()
    posts = db.query(models.Post).all()
    return  posts



@router.post("/", status_code=status.HTTP_201_CREATED, response_model=schemas.Post)#if we give like this inside the decorator, it will automatically set the status code to 201 when the post is created successfully
def create_post(post: schemas.PostCreate, db: Session = Depends(get_db)):
    # cursor.execute("""INSERT INTO posts (title, content, published) VALUES (%s, %s, %s) RETURNING *""", (post.title, post.content, post.published)) # This will insert the new post into the database and return the newly created post
    # new_post = cursor.fetchone() #this will fetch the newly created post from the database
    # connection.commit() #This helps to save the changes in the database
    new_post = models.Post(**post.dict()) #This will create a new post object from the post dictionary. The ** operator is used to unpack the dictionary into keyword arguments. This is important because the Post class expects keyword arguments, not a dictionary.
    db.add(new_post)
    db.commit()
    db.refresh(new_post) #This will refresh the new_post object with the data from the database. This is important because the new_post object will not have the id and created_at fields set until it is refreshed.
    return  new_post




@router.get("/{id}",response_model = schemas.Post)#Getting the Individual Post details
def get_post(id: int, response: Response, db: Session = Depends(get_db)):
    # cursor.execute(""" SELECT * FROM posts WHERE id = %s""", (str(id),))
    # post = cursor.fetchone()
    post = db.query(models.Post).filter(models.Post.id==id).first()

    if not post:
        #response.status_code = status.HTTP_404_NOT_FOUND 
        #eturn {"message": f"post with id: {id} was not found"}
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail = f"post with id: {id} was not found")
    return  post



@router.delete("/{id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id: int,db: Session = Depends(get_db)):
    # cursor.execute(""" DELETE FROM posts WHERE id = %s RETURNING *""", (str(id),))
    # post = cursor.fetchone()
    # connection.commit()
    post = db.query(models.Post).filter(models.Post.id==id)
    if not post.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail = f"post with id: {id} was not found")
    post.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)



@router.put("/{id}",response_model = schemas.Post)
def update_post(id: int, post: schemas.PostUpdate,db: Session = Depends(get_db)):
    # cursor.execute("""UPDATE posts SET title = %s, content = %s, published = %s WHERE id = %s RETURNING *""", (post.title, post.content, post.published, str(id),))
    # updated_post = cursor.fetchone()
    # connection.commit()
    updated_post = db.query(models.Post).filter(models.Post.id==id)
    posts = updated_post.first()
    if not posts:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND,
                            detail = f"post with id: {id} was not found")
    updated_post.update(post.dict(),synchronize_session=False)
    db.commit()
    return updated_post.first()
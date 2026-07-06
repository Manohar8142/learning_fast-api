from fastapi import FastAPI, Response, status, HTTPException, Depends
from fastapi.params import Body
from pydantic import BaseModel
from typing import Optional
from random import randrange
import psycopg2
from psycopg2.extras import RealDictCursor
import time
from .database import engine, get_db
from . import models, schemas
import sqlalchemy
from sqlalchemy.orm import Session


models.Base.metadata.create_all(bind=engine)
app = FastAPI()


while True:
    try:
        connection = psycopg2.connect(host='localhost', database='fastapi_learning', user='postgres', password='123456', cursor_factory=RealDictCursor) 
        cursor = connection.cursor()
        print("Database connection was successful")
        break
    except Exception as error:
        print("Connecting to database failed")
        print("Error: ", error)
        time.sleep(2) #wait for 2 seconds and then try to connect again

    
my_posts = [{"title": "title of post 1", "content": "content of post 1", "id": 1}, {"title": "favorite foods", "content": "I like pizza", "id": 2}]

def find_post(id):
    for p in my_posts:
        if p["id"] == id:
            return p

def find_index_post(id):
    for i ,p in enumerate(my_posts):
        if p['id'] == id:
            return i



@app.get("/")
def root():
    return {"message": "Welcome to my API!"}


@app.get("/posts")
def get_posts(db: Session = Depends(get_db)):
    # cursor.execute("""SELECT * FROM posts """)
    # posts =cursor.fetchall()
    posts = db.query(models.Post).all()
    return {"data" : posts}



@app.post("/posts", status_code=status.HTTP_201_CREATED)#if we give like this inside the decorator, it will automatically set the status code to 201 when the post is created successfully
def create_post(post: schemas.PostCreate, db: Session = Depends(get_db)):
    # cursor.execute("""INSERT INTO posts (title, content, published) VALUES (%s, %s, %s) RETURNING *""", (post.title, post.content, post.published)) # This will insert the new post into the database and return the newly created post
    # new_post = cursor.fetchone() #this will fetch the newly created post from the database
    # connection.commit() #This helps to save the changes in the database
    new_post = models.Post(**post.dict()) #This will create a new post object from the post dictionary. The ** operator is used to unpack the dictionary into keyword arguments. This is important because the Post class expects keyword arguments, not a dictionary.
    db.add(new_post)
    db.commit()
    db.refresh(new_post) #This will refresh the new_post object with the data from the database. This is important because the new_post object will not have the id and created_at fields set until it is refreshed.
    return {"data": new_post}



@app.get("/posts/latest")
def post_latest():
    post = my_posts[len(my_posts)-1]
    return {"data": post}



@app.get("/posts/{id}")#Getting the Individual Post details
def get_post(id: int, response: Response,db: Session = Depends(get_db)):
    # cursor.execute(""" SELECT * FROM posts WHERE id = %s""", (str(id),))
    # post = cursor.fetchone()
    post = db.query(models.Post).filter(models.Post.id==id).first()

    if not post:
        #response.status_code = status.HTTP_404_NOT_FOUND 
        #eturn {"message": f"post with id: {id} was not found"}
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail = f"post with id: {id} was not found")
    return {"post_details":post}



@app.delete("/posts/{id}",status_code=status.HTTP_204_NO_CONTENT)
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



@app.put("/posts/{id}")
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
    return {"data": updated_post.first()}

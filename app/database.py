import time
import psycopg2
from psycopg2.extras import RealDictCursor
from .config import settings

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

SQLALCHEMY_DATABASE_URL = f"postgresql://{settings.database_username}:{settings.database_password}@{settings.database_hostname}:{settings.database_port}/{settings.database_name}" #it should be in this format: 'postgresql://<username>:<password>@<ip-address/hostname>/<database_name>'
engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db 
    finally:
        db.close()

# while True:
#     try:
#         connection = psycopg2.connect(host='localhost', database='fastapi_learning', user='postgres', password='123456', cursor_factory=RealDictCursor) 
#         cursor = connection.cursor()
#         print("Database connection was successful")
#         break
#     except Exception as error:
#         print("Connecting to database failed")
#         print("Error: ", error)
#         time.sleep(2) #wait for 2 seconds and then try to connect again

    
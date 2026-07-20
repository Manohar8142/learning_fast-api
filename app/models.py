from .database import Base
from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.sql.expression import text
from sqlalchemy.sql.sqltypes import TIMESTAMP
from sqlalchemy import ForeignKey
from sqlalchemy.orm import relationship

class Post(Base):
    __tablename__ = "posts"
    id = Column(Integer, primary_key=True, nullable=False)
    title = Column(String, nullable=False)
    content = (Column(String, nullable=False))
    published = Column(Boolean, server_default='TRUE', nullable=False) #Server_default is used to set default value in database. This is different from default value in python. In python, default value is set when object is created. In database, default value is set when record is inserted into database.
    created_at = Column(TIMESTAMP(timezone=True), nullable=False, server_default=text('now()')) #This is used to set default value of created_at column to current timestamp. This is different from default value in python. In python, default value is set when object is created. In database, default value is set when record is inserted into database.
    owner_id = Column(Integer,ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    owner = relationship("User")
    
class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key = True, nullable=False)
    email = Column(String, nullable=False, unique=True)
    password = Column(String, nullable=False)

    created_at =Column(TIMESTAMP(timezone=True), nullable=False, server_default=text('now()'))
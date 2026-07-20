from jose import JWTError, jwt
from datetime import datetime, timedelta
from app import schemas, database, models
from sqlalchemy.orm import Session
from fastapi import Depends, status, HTTPException
from fastapi.security import OAuth2PasswordBearer
from .config import settings
#SECRET_KEY
#ALGORITHM
#EXPIRATION TIME -  This tells how long the token will be valid for. After this time,the token will expire and thye user will have to login again to get a new token. 
SECRET_KEY = settings.secret_key
ALGORITHM = settings.algorithm
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")
ACCESS_TOKEN_EXPIRE_MINUTES = settings.access_token_expire_minutes



def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    
    jwts = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return jwts

def verify_access_token(token: str, credentials_exception):
    try:
        payload  = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM]) # This will decode the token and verify that it is valid. If the token is invalid, it will raise an exception.
        id = str(payload.get("user_id")) # This will get the user_id from the payload. The payload is a dictionary that contains the data that was encoded in the token. The user_id is the id of the user that was encoded in the token. This is used to identify the user that is making the request.
        print(id)
        if not id:
            raise credentials_exception
        token_data = schemas.TokenData(id=id) # This will create a TokenData object that contains the user_id. The TokenData object is used to return the user_id to the user. The user_id is used to identify the user that is making the request.
        return token_data
    except JWTError:
        raise credentials_exception
    return token_data

def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(database.get_db)):
    credentials_exception = HTTPException(status_code = status.HTTP_401_UNAUTHORIZED, detail=f"Could not validate credentials", headers={"WWW-Authenticate": "Bearer"})
    token = verify_access_token(token, credentials_exception)
    user = db.query(models.User).filter(models.User.id == token.id).first()
    return user

    
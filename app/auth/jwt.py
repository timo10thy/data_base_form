from jose import jwt, JWTError
from typing import Optional
from datetime import timedelta, datetime
import bcrypt
import os
from dotenv import load_dotenv

SECRET_KEY = "your-secret-key"  
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRATION_MINUTES = 720  

def create_access_token(claims: dict, expires_delta: Optional[timedelta] = None) -> str:
    try:
        if expires_delta:
            expiration_time = datetime.utcnow() + expires_delta
        else:
            expiration_time = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRATION_MINUTES)


        claims.update({'exp': expiration_time})

        encoded_jwt = jwt.encode(claims, SECRET_KEY, ALGORITHM)

        return encoded_jwt
    except JWTError as e:
        raise e

def verify_access_token(token: str):
    try:
        return jwt.decode(token, SECRET_KEY, ALGORITHM)
    except JWTError as e:
        raise
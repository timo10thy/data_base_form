from app.route.database import get_db
from app.schemas.user_schema import UserCreate, UserResponse
from datetime import datetime
from typing import Annotated
from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.orm import Session
from app.models.user import Users
from app.route.user import Users
import logging
import bcrypt
from app.schemas.auth import LoginRequest, LoginResponse
from app.auth.jwt import create_access_token
from app.middlewares.auth import AuthMiddleware



logger = logging.getLogger(__name__)

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/login", status_code=status.HTTP_200_OK, response_model=LoginResponse)
def login(login_request: LoginRequest, db: Session = Depends(get_db)):

    
    user = db.query(Users).filter(Users.email == login_request.email).first()

    if not user:
        raise HTTPException(status_code=400, detail="Email does not exist")

   
    password_match = bcrypt.checkpw(
        login_request.password.encode("utf-8"),
        user.password.encode("utf-8")
    )

    if not password_match:
        raise HTTPException(status_code=400, detail="Invalid password")

  
    claims = {
        "sub": str(user.id),
        "email": user.email,
        "user_id": user.id
    }

    access_token = create_access_token(claims)

    
    return LoginResponse(
        access_token=access_token,
        token_type="bearer",
        email=user.email,
        user_id=user.id
    )

@router.get("/me")
def get_me(current_user = Depends(AuthMiddleware)):
    return {
        "id": current_user.id,
        "name": current_user.name,
        "email": current_user.email,
    }



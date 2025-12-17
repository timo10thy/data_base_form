from fastapi import APIRouter, Depends, status, HTTPException, Form, File, UploadFile   
from sqlalchemy.orm import Session
from app.models.user import Users
from .database import get_db
from app.schemas.user_schema import UserCreate, UserResponse
from typing import Annotated
from app.middlewares.auth import AuthMiddleware
import bcrypt
import logging
import aiofiles
import shutil
import os
from uuid import uuid4

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/user", tags=["Users"])

db_dependency = Annotated[Session, Depends(get_db)]

UPLOAD_DIR = "app/static/uploads"   
os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post("/create", response_model = UserResponse, status_code = status.HTTP_201_CREATED)
def create_user(user_data: UserCreate, db:db_dependency):

    try:
        email_exist = db.query(Users).filter(Users.email == user_data.email).first()
        if email_exist:
            raise HTTPException(status_code=400, detail="Email already exist")
      
        user_name = db.query(Users).filter(Users.username == user_data.username).first()
        if user_name:
            raise HTTPException(status_code=400,detail ="username already exist")
        hashed_password = bcrypt.hashpw(user_data.password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")
        new_user= Users(
            name= user_data.name,
            email = user_data.email,
            username=  user_data.username,
            password= hashed_password,
            gender = user_data.gender,
            role="USER"
        )
        db.add(new_user)
        db.commit()
        db.refresh(new_user)

        return new_user
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Failed to create user: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Failed to create user")

#  id= Column(Integer, primary_key = True, nullable=False, index=True)
#     name = Column(String(100), nullable=False)
#     email = Column(String(100), unique=True, nullable=False)
#     username = Column(String(100), unique=True, nullable=False)
#     password= Column(String(300), nullable=False)
#     gender= Column(Enum('M', 'F'), nullable=False)
#     image = Column(String(400),nullable=False)
#     created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
#     update_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now, nullable=False)


@router.post("/update", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def update_user(
    image: UploadFile = File(...),
    current_user=Depends(AuthMiddleware),
    db: Session = Depends(get_db)
):
    if not current_user:
        raise HTTPException(status_code=403, detail="Unauthorized")
    

    image_ext = image.filename.split(".")[-1]
    image_name = f"{uuid4()}.{image_ext}"
    file_path = f"{UPLOAD_DIR}/{image_name}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(image.file, buffer)

    current_user.image = file_path
    db.commit()
    db.refresh(current_user)

    return {
        "id": current_user.id,
        "name": current_user.name,
        "email": current_user.email,
        "username": current_user.username,
        "gender": current_user.gender,
        "image": current_user.image,
        "created_at": current_user.created_at,
        "update_at": current_user.update_at,
    }



        

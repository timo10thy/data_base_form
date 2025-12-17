from pydantic import BaseModel
from datetime import datetime
from typing import Optional



class UserCreate(BaseModel):
    name: str
    email: str
    username: str
    password:str
    gender: str    
class UserResponse(BaseModel):
    id:int
    name:str
    email: str
    username: str   
    gender: str
    role: str
    image:Optional[str]
    created_at: datetime
    update_at: datetime

class UserUpdate(BaseModel):
    name: Optional[str]
    email: Optional[str]
    username: Optional[str]
    password: Optional[str]
    gender: Optional[str]
    image: Optional[str]  

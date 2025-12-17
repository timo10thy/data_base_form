from app.models.basemodel import Base
from sqlalchemy import Column, Integer, String, DateTime, Enum, func



class Users(Base):
    __tablename__ = "users"

    id= Column(Integer, primary_key = True, nullable=False, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    username = Column(String(100), unique=True, nullable=False)
    password= Column(String(300), nullable=False)
    gender= Column(Enum('M', 'F'), nullable=False)
    role = Column(Enum('ADMIN', 'USER'), nullable =False)
    image = Column(String(400),nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    update_at = Column(
    DateTime(timezone=True),
    server_default=func.now(),
    server_onupdate=func.now(),  
    nullable=False
)


from fastapi import FastAPI
from starlette.middleware.sessions import SessionMiddleware
from app.route.database import engine
from app.route import user
from app.route import auth
from app.route import autho
from app.route import admin
from .models.user import Users
from .models.basemodel import Base
import logging
import os


logger = logging.getLogger(__name__)

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Form login",
    version="0.0.1",
    description="registration form"
)

# ⭐ REQUIRED FOR AUTH0 SESSION STORAGE
app.add_middleware(
    SessionMiddleware,
    secret_key=os.getenv("JWT_SECRET_KEY")  # must be a REAL secret, not a command
)

# Routers
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(autho.router)
app.include_router(admin.router)


@app.get("/")
def homepage():
    return {
        "message": "welcome to identity website fine missing person"
    }

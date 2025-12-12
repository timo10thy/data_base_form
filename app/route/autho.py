from fastapi import APIRouter, Request, Depends, HTTPException
from fastapi.responses import RedirectResponse
from app.config.auth0 import oauth, AUTH0_CALLBACK_URL
from app.auth.jwt import create_access_token
from app.route.database import get_db
from sqlalchemy.orm import Session
from app.models.user import Users
from app.middlewares.auth import AuthMiddleware

router = APIRouter(prefix="/autho", tags=["Auth0"])

# Login redirect to Auth0
@router.get("/login")
async def login(request: Request):
    return await oauth.auth0.authorize_redirect(request, AUTH0_CALLBACK_URL)

# Callback route after Auth0 login
@router.get("/callback")
async def callback(request: Request, db: Session = Depends(get_db)):
    token = await oauth.auth0.authorize_access_token(request)
    user_info = await oauth.auth0.parse_id_token(request, token)

    email = user_info.get("email")
    name = user_info.get("name")

    if not email:
        raise HTTPException(status_code=400, detail="Email not returned by Auth0")

    user = db.query(Users).filter(Users.email == email).first()
    if not user:
        user = Users(
            name=name,
            email=email,
            username=email.split("@")[0],
            password="",  # no password needed
            gender="M"    # optional
        )
        db.add(user)
        db.commit()
        db.refresh(user)

    claims = {
        "sub": str(user.id),
        "email": user.email,
        "user_id": user.id
    }
    access_token = create_access_token(claims)

    request.session["user"] = dict(user_info)

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user_id": user.id,
        "email": user.email
    }

# Current user info
# @router.get("/me")
# def get_me(current_user = Depends(AuthMiddleware)):
#     return {
#         "id": current_user.id,
#         "name": current_user.name,
#         "email": current_user.email,
#     }

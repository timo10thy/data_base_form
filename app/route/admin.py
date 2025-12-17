from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.orm import Session
from app.models.user import Users
from .database import get_db
from app.schemas.user_schema import UserResponse
from app.schemas.admin_schema import PromoteUserRequest
from app.middlewares.auth import AuthMiddleware
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/admin", tags=["ADMIN"])

@router.post("/promote/{user_id}", response_model=UserResponse, status_code=status.HTTP_200_OK)
def promote_user(
    user_id: int,
    request: PromoteUserRequest,
    current_user=Depends(AuthMiddleware),
    db: Session = Depends(get_db)
):
    try:
        # Confirm explicit promotion
        if not request.confirm:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Promotion not confirmed"
            )

        # Check if any admin exists
        existing_admin = db.query(Users).filter(Users.role == "ADMIN").first()

        # Only admins can promote users, unless no admin exists yet
        if existing_admin and current_user.role != "ADMIN":
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Only admins can promote users."
            )

        # Find the target user
        user_to_promote = db.query(Users).filter(Users.id == user_id).first()
        if not user_to_promote:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

        # Promote to admin
        user_to_promote.role = "ADMIN"
        db.commit()
        db.refresh(user_to_promote)

        logger.info(f"User {user_to_promote.username} promoted to admin by {current_user.username}")
        return user_to_promote

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Failed to promote user: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Failed to promote user")

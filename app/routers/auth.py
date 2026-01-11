from fastapi import APIRouter, Depends, HTTPException, status
from app.core.config import SECRET_KEY, ALGORITHM
from jose import JWTError, jwt
from sqlalchemy.orm import Session
from app.deps.db import get_db
from app.models.user import User
from app.schemas.auth import LoginRequest, TokenResponse
from app.core.jwt import create_access_token, create_refresh_token
from app.core.security import get_current_user, verify_password

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/login")
def login(user_credentials: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == user_credentials.email).first()
    if not user or not verify_password(user_credentials.password, user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )
    access_token = create_access_token(data={"user_id": user.id})
    refresh_tokens = create_refresh_token(data={"user_id": user.id})
    user.refresh_tokens = refresh_tokens
    db.commit()
    return {
        "access_token": access_token,
        "refresh_token": refresh_tokens,
        "token_type": "bearer"
        
    }

@router.post("/refresh")
def refresh_token(refresh_token: str, db: Session = Depends(get_db)):
    try:
        payload = jwt.decode(refresh_token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: int = payload.get("user_id")
        if user_id is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Could not validate credentials"
            )
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials"
        )
    user = db.query(User).filter(User.id == user_id).first()
    if not user or user.refresh_tokens != refresh_token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials"
        )
    new_access_token = create_access_token(data={"user_id": user.id})

    return {
        "access_token": new_access_token
     }

@router.post("/logout")
def logout(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    current_user.refresh_tokens = None
    db.commit()
    return {
        "detail": "Successfully logged out"
    }
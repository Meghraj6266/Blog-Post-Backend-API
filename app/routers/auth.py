# app/routers/auth.py
from fastapi import APIRouter, HTTPException, status, Depends, Form
from ..models import User
from ..schemas import UserCreate, UserRead
from ..crud import create_user, authenticate_user
from ..auth import create_access_token

router = APIRouter()

@router.post("/signup", response_model=UserRead)
def signup(user: UserCreate):
    """
    Register a new user.
    """
    try:
        db_user = create_user(user)
        if not db_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="User already exists"
            )
        return db_user
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )

@router.post("/login")
def login(username: str = Form(...), password: str = Form(...)):
    """
    Authenticate user and return JWT token.
    """
    try:
        user = authenticate_user(username, password)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid credentials"
            )
        # Pass user.id directly
        token = create_access_token(user.id)
        return {"access_token": token, "token_type": "bearer"}
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )

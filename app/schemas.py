# app/schemas.py
from typing import Optional
from pydantic import BaseModel, EmailStr

# ---------------- User Schemas ----------------
class UserCreate(BaseModel):
    username: str
    email: Optional[EmailStr] = None
    password: str  # raw password input

class UserRead(BaseModel):
    id: int
    username: str
    email: Optional[str] = None

    class Config:
        orm_mode = True

class Token(BaseModel):
    access_token: str
    token_type: str

# ---------------- Post Schemas ----------------
class PostCreate(BaseModel):
    title: str
    content: str

class PostRead(BaseModel):
    id: int
    title: str
    content: str
    image: Optional[str]
    author_id: Optional[int]

    class Config:
        orm_mode = True

class PostUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None

# app/routers/posts.py
import os
from fastapi import APIRouter, Depends, File, UploadFile, HTTPException, status, Form
from typing import List, Optional
from ..schemas import PostCreate, PostRead, PostUpdate
from ..crud import create_post, get_post, update_post as crud_update_post, delete_post, get_posts
from ..auth import get_current_user
from ..models import User, Post
from sqlmodel import Session
from ..database import engine
from pathlib import Path
import shutil

router = APIRouter()

IMAGES_DIR = Path("images")
IMAGES_DIR.mkdir(parents=True, exist_ok=True)

@router.get("/posts", response_model=List[PostRead])
def read_posts(title: Optional[str] = None, author: Optional[str] = None):
    return get_posts(title=title, author_username=author)

@router.get("/posts/{post_id}", response_model=PostRead)
def read_post(post_id: int):
    post = get_post(post_id)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    return post

@router.post("/posts", response_model=PostRead, status_code=status.HTTP_201_CREATED)
def create_new_post(
    title: str = Form(...),
    content: str = Form(...),
    image: UploadFile | None = File(None),
    current_user: User = Depends(get_current_user),
):
    image_path = None
    if image:
        # save file to images/ folder
        dest = IMAGES_DIR / image.filename
        with open(dest, "wb") as buffer:
            shutil.copyfileobj(image.file, buffer)
        image_path = str(dest)

    post = create_post(title=title, content=content, author_id=current_user.id, image=image_path)
    return post

@router.put("/posts/{post_id}", response_model=PostRead)
def update_existing_post(
    post_id: int,
    payload: PostUpdate,
    current_user: User = Depends(get_current_user),
):
    post = get_post(post_id)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    if post.author_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized")
    if payload.title is not None:
        post.title = payload.title
    if payload.content is not None:
        post.content = payload.content
    post = crud_update_post(post)
    return post

@router.delete("/posts/{post_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_existing_post(post_id: int, current_user: User = Depends(get_current_user)):
    post = get_post(post_id)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    if post.author_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized")
    delete_post(post)
    return

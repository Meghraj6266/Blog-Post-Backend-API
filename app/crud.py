# app/crud.py
from sqlmodel import Session, select
from .models import User, Post
from .database import engine
from .auth import get_password_hash, verify_password
from .schemas import UserCreate

# ---------------- Users ----------------
def create_user(user: UserCreate) -> User:
    """
    Create a new user from a Pydantic model.
    Returns None if username already exists.
    """
    with Session(engine) as session:
        existing = session.exec(select(User).where(User.username == user.username)).first()
        if existing:
            return None  # username taken

        hashed = get_password_hash(user.password)
        db_user = User(
            username=user.username,
            email=user.email,
            hashed_password=hashed
        )
        session.add(db_user)
        session.commit()
        session.refresh(db_user)
        return db_user

def authenticate_user(username: str, password: str):
    """
    Verify username and password. Returns user if valid.
    """
    with Session(engine) as session:
        user = session.exec(select(User).where(User.username == username)).first()
        if not user:
            return None
        if not verify_password(password, user.hashed_password):
            return None
        return user

# ---------------- Posts ----------------
def create_post(title: str, content: str, author_id: int, image: str = None) -> Post:
    post = Post(title=title, content=content, author_id=author_id, image=image)
    with Session(engine) as session:
        session.add(post)
        session.commit()
        session.refresh(post)
    return post

def get_post(post_id: int):
    with Session(engine) as session:
        return session.get(Post, post_id)

def update_post(post: Post):
    with Session(engine) as session:
        session.add(post)
        session.commit()
        session.refresh(post)
    return post

def delete_post(post: Post):
    with Session(engine) as session:
        session.delete(post)
        session.commit()

def get_posts(title: str = None, author_username: str = None):
    with Session(engine) as session:
        statement = select(Post)
        if title:
            statement = statement.where(Post.title.contains(title))
        if author_username:
            user = session.exec(select(User).where(User.username == author_username)).first()
            if user:
                statement = statement.where(Post.author_id == user.id)
            else:
                return []
        return session.exec(statement).all()

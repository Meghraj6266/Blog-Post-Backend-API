# app/main.py
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from .database import init_db
from .routers import auth as auth_router, posts as posts_router
from .routers import auth as auth_router, posts as posts_router


app = FastAPI(title="Blog API")

# Run database initialization on startup
@app.on_event("startup")
def on_startup():
    init_db()

# Include API routers
app.include_router(auth_router.router, prefix="/auth", tags=["Authentication"])
app.include_router(posts_router.router, prefix="", tags=["Posts"])  # no prefix for posts

# Serve uploaded images
app.mount("/images", StaticFiles(directory="images"), name="images")

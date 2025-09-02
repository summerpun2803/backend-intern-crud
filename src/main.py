# src/main.py
from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from . import models, schemas, crud, auth
from .database import engine, SessionLocal

# Create tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="LawVriksh Blog API", version="1.0")

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# --- USER ROUTES ---
@app.post("/users", response_model=schemas.UserResponse, status_code=201)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = crud.get_user_by_username(db, user.username)
    if db_user:
        raise HTTPException(status_code=400, detail="Username already taken")
    return crud.create_user(db, user)

# --- AUTH ROUTE ---
@app.post("/api/token")
def login_for_access_token(
    user: schemas.UserCreate,
    db: Session = Depends(get_db)
):
    user = auth.authenticate_user(db, user.username, user.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token = auth.create_access_token(data={"sub": str(user.id)})
    return {"access_token": access_token, "token_type": "bearer"}

# --- BLOG ROUTES ---
@app.get("/api/posts", response_model=List[schemas.BlogResponse])
def read_blogs(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    blogs = crud.get_blogs(db, skip, limit)
    enriched = []
    for blog in blogs:
        enriched.append({
            "id": blog.id,
            "title": blog.title,
            "content": blog.content,
            "author_id": blog.author_id,
            "author": blog.author,
            "created_at": blog.created_at,
            "comment_count": len(blog.comments),
            "like_count": crud.get_like_count(db, blog.id)
        })
    return enriched

@app.get("/api/posts/{blog_id}", response_model=schemas.BlogResponse)
def read_blog(blog_id: int, db: Session = Depends(get_db)):
    blog = crud.get_blog(db, blog_id)
    if not blog:
        raise HTTPException(status_code=404, detail="Blog not found")
    return {
        "id": blog.id,
        "title": blog.title,
        "content": blog.content,
        "author_id": blog.author_id,
        "author": blog.author,
        "created_at": blog.created_at,
        "comment_count": len(blog.comments),
        "like_count": crud.get_like_count(db, blog_id)
    }

@app.post("/api/posts", response_model=schemas.BlogResponse, status_code=201)
def create_blog(
    blog: schemas.BlogCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user)
):
    return crud.create_blog(db, blog, author_id=current_user.id)

@app.put("/api/posts/{blog_id}", response_model=schemas.BlogResponse)
def update_blog(
    blog_id: int,
    blog: schemas.BlogCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user)
):
    updated = crud.update_blog(db, blog_id, blog, current_user.id)
    if not updated:
        raise HTTPException(status_code=403, detail="Not allowed to edit")
    return updated

@app.delete("/api/posts/{blog_id}", status_code=204)
def delete_blog(
    blog_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user)
):
    success = crud.delete_blog(db, blog_id, current_user.id)
    if not success:
        raise HTTPException(status_code=403, detail="Not allowed to delete")
    return

# --- COMMENT ROUTES ---
@app.post("/api/posts/{blog_id}/comment", response_model=schemas.CommentResponse, status_code=201)
def add_comment(
    blog_id: int,
    comment: schemas.CommentCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user)
):
    if not crud.get_blog(db, blog_id):
        raise HTTPException(status_code=404, detail="Blog not found")
    return crud.create_comment(db, comment, user_id=current_user.id, blog_id=blog_id)

@app.get("/api/posts/{blog_id}/comments", response_model=List[schemas.CommentResponse])
def get_comments(blog_id: int, db: Session = Depends(get_db)):
    if not crud.get_blog(db, blog_id):
        raise HTTPException(status_code=404, detail="Blog not found")
    return crud.get_comments(db, blog_id)

# --- LIKE ROUTES ---
@app.post("/api/posts/{blog_id}/like", status_code=200)
def like_blog(
    blog_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user)
):
    result = crud.like_blog(db, current_user.id, blog_id)
    if result is None:
        raise HTTPException(status_code=400, detail="Already liked")
    return {"message": "Liked successfully", "total_likes": crud.get_like_count(db, blog_id)}
# src/crud.py
from sqlalchemy.orm import Session
from . import models, schemas, auth
from sqlalchemy.orm import joinedload

# --- BLOG CRUD ---
def get_blog(db: Session, blog_id: int):
    return db.query(models.Blog)\
             .options(joinedload(models.Blog.author))\
             .filter(models.Blog.id == blog_id).first()

def get_blogs(db: Session, skip: int = 0, limit: int = 10):
    return db.query(models.Blog).offset(skip).limit(limit).all()

def create_blog(db: Session, blog: schemas.BlogCreate, author_id: int):
    db_blog = models.Blog(title=blog.title, content=blog.content, author_id=author_id)
    db.add(db_blog)
    db.commit()
    db.refresh(db_blog)
    return db_blog

def update_blog(db: Session, blog_id: int, blog: schemas.BlogCreate, author_id: int):
    db_blog = get_blog(db, blog_id)
    if not db_blog or db_blog.author_id != author_id:
        return None
    db_blog.title = blog.title
    db_blog.content = blog.content
    db.commit()
    db.refresh(db_blog)
    return db_blog

def delete_blog(db: Session, blog_id: int, author_id: int):
    db_blog = get_blog(db, blog_id)
    if not db_blog or db_blog.author_id != author_id:
        return False
    db.delete(db_blog)
    db.commit()
    return True

# --- COMMENT CRUD ---
def get_comments(db: Session, blog_id: int):
    return db.query(models.Comment).filter(models.Comment.blog_id == blog_id).all()

def create_comment(db: Session, comment: schemas.CommentCreate, user_id: int, blog_id: int):
    db_comment = models.Comment(content=comment.content, user_id=user_id, blog_id=blog_id)
    db.add(db_comment)
    db.commit()
    db.refresh(db_comment)
    return db_comment

# --- LIKE CRUD ---
def like_blog(db: Session, user_id: int, blog_id: int):
    existing = db.query(models.Like).filter(models.Like.user_id == user_id, models.Like.blog_id == blog_id).first()
    if existing:
        return None
    db_like = models.Like(user_id=user_id, blog_id=blog_id)
    db.add(db_like)
    db.commit()
    return db_like

def get_like_count(db: Session, blog_id: int):
    return db.query(models.Like).filter(models.Like.blog_id == blog_id).count()

# --- USER ---
def get_user_by_userId(db: Session, id: int):
    return db.query(models.User).filter(models.User.id == id).first()

def get_user_by_username(db: Session, username: str):
    return db.query(models.User).filter(models.User.username == username).first()

def create_user(db: Session, user: schemas.UserCreate):
    hashed_password = auth.get_password_hash(user.password)
    print(hashed_password)
    db_user = models.User(username=user.username, password=hashed_password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user
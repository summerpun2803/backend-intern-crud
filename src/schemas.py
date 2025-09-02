# src/schemas.py
from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List

# User
class UserBase(BaseModel):
    username: str

class UserCreate(UserBase):
    password: str

class UserResponse(UserBase):
    id: int
    class Config:
        from_attributes = True

# Blog
class BlogBase(BaseModel):
    title: str
    content: str

class BlogCreate(BlogBase):
    pass

class BlogResponse(BlogBase):
    id: int
    author_id: int
    author: UserResponse
    created_at: Optional[datetime] = None
    comment_count: int = 0
    like_count: int = 0

    class Config:
        from_attributes = True

# Comment
class CommentBase(BaseModel):
    content: str

class CommentCreate(CommentBase):
    pass

class CommentResponse(CommentBase):
    id: int
    user_id: int
    blog_id: int
    user: UserResponse
    created_at: datetime

    class Config:
        from_attributes = True

# Like
class LikeResponse(BaseModel):
    id: int
    user_id: int
    blog_id: int

    class Config:
        from_attributes = True
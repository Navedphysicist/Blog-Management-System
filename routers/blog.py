from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from db.database import get_db
from db import models
from schemas import BlogDisplay

router = APIRouter(
    prefix="/blog",
    tags=["Blogs"]
)

# Create a new blog


@router.post("/", response_model=BlogDisplay)
def create_blog(title: str, content: str, db: Session = Depends(get_db)):
    new_blog = models.Blog(title=title, content=content)
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog


# Get all blogs
@router.get("/", response_model=List[BlogDisplay])
def get_all_blogs(db: Session = Depends(get_db)):
    blogs = db.query(models.Blog).all()
    return blogs


# Update blog (PUT)
@router.put("/{id}", response_model=BlogDisplay)
def update_blog(id: int, title: str, content: str, db: Session = Depends(get_db)):
    blog = db.query(models.Blog).filter(models.Blog.id == id).first()
    if not blog:
        raise HTTPException(status_code=404, detail="Blog not found")
    blog.title = title
    blog.content = content
    db.commit()
    db.refresh(blog)
    return blog


# Partially update blog (PATCH)
@router.patch("/{id}", response_model=BlogDisplay)
def patch_blog(id: int, title: Optional[str] = None, content: Optional[str] = None, db: Session = Depends(get_db)):
    blog = db.query(models.Blog).filter(models.Blog.id == id).first()
    if not blog:
        raise HTTPException(status_code=404, detail="Blog not found")
    if title:
        blog.title = title
    if content:
        blog.content = content
    db.commit()
    db.refresh(blog)
    return blog


# Delete a blog
@router.delete("/{id}")
def delete_blog(id: int, db: Session = Depends(get_db)):
    blog = db.query(models.Blog).filter(models.Blog.id == id).first()
    if not blog:
        raise HTTPException(status_code=404, detail="Blog not found")
    db.delete(blog)
    db.commit()
    return {"message": "Blog deleted successfully!"}

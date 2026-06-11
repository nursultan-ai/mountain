from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from mysite.database.db import get_db
from mysite.database.models import BlogPost
from mysite.database.schema import BlogPostResponse

router = APIRouter(prefix="/blog", tags=["3. Travel Blog"])

@router.get("/", response_model=List[BlogPostResponse])
def get_all_blog_posts(db: Session = Depends(get_db)):
    return db.query(BlogPost).order_by(BlogPost.created_at.desc()).all()

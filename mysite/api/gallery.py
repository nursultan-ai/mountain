from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from mysite.database.db import get_db
from mysite.database.models import GalleryImage
from mysite.database.schema import GalleryImageResponse

router = APIRouter(prefix="/gallery", tags=["4. Photo Gallery"])

@router.get("/", response_model=List[GalleryImageResponse])
def get_gallery_images(db: Session = Depends(get_db)):
    return db.query(GalleryImage).all()

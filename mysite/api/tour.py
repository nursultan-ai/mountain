from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List, Optional

from mysite.database.db import get_db
from mysite.database.models import Tour
from mysite.database.schema import TourResponse, TourCreate

router = APIRouter(prefix="/tours", tags=["2. Mountain Tours"])

@router.get("/", response_model=List[TourResponse])
def get_all_tours(
    location: Optional[str] = None,
    max_price: Optional[float] = None,
    is_popular: Optional[bool] = None,
    db: Session = Depends(get_db)
):
    query = db.query(Tour)
    if location:
        query = query.filter(Tour.location.ilike(f"%{location}%"))
    if max_price:
        query = query.filter(Tour.price <= max_price)
    if is_popular is not None:
        query = query.filter(Tour.is_popular == is_popular)
    return query.all()

@router.post("/", response_model=TourResponse, status_code=status.HTTP_201_CREATED)
def create_new_tour(tour_data: TourCreate, db: Session = Depends(get_db)):
    new_tour = Tour(**tour_data.model_dump())
    db.add(new_tour)
    db.commit()
    db.refresh(new_tour)
    return new_tour

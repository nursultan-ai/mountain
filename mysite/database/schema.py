from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from datetime import datetime

# ==========================================
# 👤 СХЕМЫ: АУТЕНТИФИКАЦИЯ (AUTH)
# ==========================================
class UserBase(BaseModel):
    email: EmailStr

class UserCreate(UserBase):
    password: str
    full_name: Optional[str] = None

class UserResponse(UserBase):
    id: int
    full_name: Optional[str]
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str

# ==========================================
# 🏔️ СХЕМЫ: ТУРЫ (TOURS)
# ==========================================
class TourBase(BaseModel):
    title: str
    description: str
    location: str
    start_date: datetime
    end_date: datetime
    price: float
    max_participants: int
    image_url: Optional[str] = None

class TourCreate(TourBase):
    is_popular: Optional[bool] = False

class TourResponse(TourBase):
    id: int
    rating: float
    is_popular: bool

    class Config:
        from_attributes = True

# Фильтр для сложного поиска по турам из Figma
class TourSearchFilter(BaseModel):
    location: Optional[str] = None
    date: Optional[datetime] = None
    participants: Optional[int] = Field(None, description="Количество свободных мест")
    max_price: Optional[float] = None

# ==========================================
# 💳 СХЕМЫ: БРОНИРОВАНИЕ И ОТЗЫВЫ
# ==========================================
class BookingCreate(BaseModel):
    tour_id: int
    participants_count: int = 1

class BookingResponse(BaseModel):
    id: int
    user_id: int
    tour_id: int
    participants_count: int
    total_price: float
    status: str
    created_at: datetime

    class Config:
        from_attributes = True

class ReviewCreate(BaseModel):
    tour_id: int
    rating: int = Field(..., ge=1, le=5)  # Оценка строго от 1 до 5
    comment: Optional[str] = None

class ReviewResponse(ReviewCreate):
    id: int
    user_id: int
    created_at: datetime

    class Config:
        from_attributes = True

# ==========================================
# 📰 СХЕМЫ: БЛОГ И ГАЛЕРЕЯ
# ==========================================
class BlogPostResponse(BaseModel):
    id: int
    title: str
    content: str
    author: str
    image_url: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True

class GalleryImageResponse(BaseModel):
    id: int
    title: Optional[str]
    image_url: str

    class Config:
        from_attributes = True

# ==========================================
# 📧 СХЕМЫ: NEWSLETTER (РАССЫЛКА)
# ==========================================
class NewsletterSubscribe(BaseModel):
    email: EmailStr

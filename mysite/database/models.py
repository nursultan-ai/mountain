import datetime
from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime, Boolean, Table
from sqlalchemy.orm import relationship
from mysite.database.db import Base

# ==========================================
# 👤 СУЩНОСТЬ: ПОЛЬЗОВАТЕЛИ И АУТЕНТИФИКАЦИЯ
# ==========================================
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    full_name = Column(String, nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    # Связи: один пользователь может делать много бронирований и писать много отзывов
    bookings = relationship("Booking", back_populates="user")
    reviews = relationship("Review", back_populates="user")


# ==========================================
# 🏔️ СУЩНОСТЬ: ТУРЫ И НАПРАВЛЕНИЯ
# ==========================================
class Tour(Base):
    __tablename__ = "tours"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True, nullable=False)
    description = Column(String, nullable=False)
    location = Column(String, index=True, nullable=False)  # Поиск по локации
    start_date = Column(DateTime, nullable=False)          # Поиск по дате
    end_date = Column(DateTime, nullable=False)
    price = Column(Float, nullable=False)                  # Поиск по цене
    max_participants = Column(Integer, nullable=False)     # Ограничение по участникам
    rating = Column(Float, default=0.0)                    # Рейтинг направления
    is_popular = Column(Boolean, default=False)            # Флаг "Популярное направление"
    image_url = Column(String, nullable=True)

    # Связи
    bookings = relationship("Booking", back_populates="tour")
    reviews = relationship("Review", back_populates="tour")


# ==========================================
# 💳 СУЩНОСТЬ: БРОНИРОВАНИЕ
# ==========================================
class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    tour_id = Column(Integer, ForeignKey("tours.id"), nullable=False)
    participants_count = Column(Integer, default=1)       # Сколько человек едет
    total_price = Column(Float, nullable=False)
    status = Column(String, default="pending")             # pending, confirmed, cancelled
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    # Обратные связи
    user = relationship("User", back_populates="bookings")
    tour = relationship("Tour", back_populates="bookings")


# ==========================================
# ⭐ СУЩНОСТЬ: ОТЗЫВЫ И РЕЙТИНГ
# ==========================================
class Review(Base):
    __tablename__ = "reviews"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    tour_id = Column(Integer, ForeignKey("tours.id"), nullable=False)
    rating = Column(Integer, nullable=False)               # Оценка от 1 до 5
    comment = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    # Обратные связи
    user = relationship("User", back_populates="reviews")
    tour = relationship("Tour", back_populates="reviews")


# ==========================================
# 📰 СУЩНОСТЬ: БЛОГ (СТАТЬИ О ПУТЕШЕСТВИЯХ)
# ==========================================
class BlogPost(Base):
    __tablename__ = "blog_posts"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    content = Column(String, nullable=False)               # Текст статьи
    author = Column(String, default="Admin")
    image_url = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)


# ==========================================
# 📸 СУЩНОСТЬ: ФОТО-ГАЛЕРЕЯ
# ==========================================
class GalleryImage(Base):
    __tablename__ = "gallery_images"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=True)                  # Название фото/локации
    image_url = Column(String, nullable=False)             # Ссылка на AWS S3 или локальный файл
    created_at = Column(DateTime, default=datetime.datetime.utcnow)


# ==========================================
# 📧 СУЩНОСТЬ: NEWSLETTER (ПОДПИСКА)
# ==========================================
class NewsletterSubscriber(Base):
    __tablename__ = "newsletter_subscribers"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    subscribed_at = Column(DateTime, default=datetime.datetime.utcnow)

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from mysite.database.db import get_db
from mysite.database.models import NewsletterSubscriber
from mysite.database.schema import NewsletterSubscribe

router = APIRouter(prefix="/newsletter", tags=["5. Email Newsletter"])


@router.post("/subscribe", status_code=status.HTTP_201_CREATED)
def subscribe_to_newsletter(data: NewsletterSubscribe, db: Session = Depends(get_db)):
    existing = db.query(NewsletterSubscriber).filter(NewsletterSubscriber.email == data.email).first()
    if existing:
        return {"message": "Этот Email уже подписан на рассылку!"}

    subscriber = NewsletterSubscriber(email=data.email)
    db.add(subscriber)
    db.commit()
    return {"message": "Успешно! Вы подписались на новости горного туризма."}

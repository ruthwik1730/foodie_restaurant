from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Review, Restaurant
from app.schemas import ReviewCreate, ReviewResponse
from app.security import get_current_user

router = APIRouter(prefix="/reviews", tags=["Reviews"])

@router.post("/", response_model=ReviewResponse)
def add_review(
    review: ReviewCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    restaurant = db.query(Restaurant).filter(Restaurant.id == review.restaurant_id).first()
    if not restaurant:
        raise HTTPException(status_code=404, detail="Restaurant not found")

    new_review = Review(
        user_id=current_user.id,
        restaurant_id=review.restaurant_id,
        rating=review.rating,
        comment=review.comment
    )

    db.add(new_review)
    db.commit()
    db.refresh(new_review)

    return new_review


@router.get("/restaurant/{restaurant_id}", response_model=List[ReviewResponse])
def get_reviews(restaurant_id: int, db: Session = Depends(get_db)):
    return db.query(Review).filter(
        Review.restaurant_id == restaurant_id
    ).all()

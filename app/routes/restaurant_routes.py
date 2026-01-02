from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Restaurant
from app.schemas import RestaurantCreate
from app.dependencies import role_required
from sqlalchemy import func
from app.models import Review

router = APIRouter()

@router.post("/")
def create_restaurant(
    data: RestaurantCreate,
    db: Session = Depends(get_db),
    current_user = Depends(role_required("admin"))  
):
    restaurant = Restaurant(
        name=data.name,
        location=data.location
    )
    db.add(restaurant)
    db.commit()
    db.refresh(restaurant)
    return restaurant



@router.get("/{restaurant_id}/rating")
def get_avg_rating(restaurant_id: int, db: Session = Depends(get_db)):
    avg_rating = db.query(func.avg(Review.rating))\
                   .filter(Review.restaurant_id == restaurant_id)\
                   .scalar()
    return {"restaurant_id": restaurant_id, "average_rating": round(avg_rating or 0, 2)}

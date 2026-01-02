from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.database import get_db
from app.models import Order, Restaurant, MenuItem

router = APIRouter(prefix="/analytics", tags=["Analytics"])



@router.get("/avg-delivery-time")
def avg_delivery_time(db: Session = Depends(get_db)):
    result = db.query(
        func.avg(
            func.timestampdiff(func.second, Order.created_at, Order.delivered_at)
        )
    ).filter(Order.delivered_at != None).scalar()

    if not result:
        return {"average_delivery_minutes": 0}

    return {"average_delivery_minutes": round(result / 60, 2)}



@router.get("/peak-hours")
def peak_order_hours(db: Session = Depends(get_db)):
    data = db.query(
        func.hour(Order.created_at).label("hour"),
        func.count(Order.id).label("total")
    ).group_by("hour").order_by(func.count(Order.id).desc()).all()

    return [{"hour": h, "orders": c} for h, c in data]



@router.get("/top-restaurants")
def top_restaurants(db: Session = Depends(get_db)):
    data = db.query(
        Restaurant.name,
        func.count(Order.id).label("total_orders")
    ).join(MenuItem, MenuItem.restaurant_id == Restaurant.id)\
     .join(Order, Order.id == MenuItem.id)\
     .group_by(Restaurant.id)\
     .order_by(func.count(Order.id).desc())\
     .limit(5)\
     .all()

    return [{"restaurant": r, "orders": o} for r, o in data]

from sqlalchemy import func, cast, Date


@router.get("/orders-per-day")
def orders_per_day(db: Session = Depends(get_db)):
    data = db.query(
        cast(Order.created_at, Date).label("date"),
        func.count(Order.id).label("orders")
    ).group_by("date").order_by("date").all()

    return [{"date": str(d), "orders": o} for d, o in data]



@router.get("/orders-per-hour")
def orders_per_hour(db: Session = Depends(get_db)):
    data = db.query(
        func.hour(Order.created_at).label("hour"),
        func.count(Order.id).label("orders")
    ).group_by("hour").order_by("hour").all()

    return [{"hour": h, "orders": o} for h, o in data]

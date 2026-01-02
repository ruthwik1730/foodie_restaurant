from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Order
from app.dependencies import role_required

router = APIRouter()


@router.get("/")
def get_notifications(
    db: Session = Depends(get_db),
    user=Depends(role_required("user"))
):
    orders = db.query(Order).filter(
        Order.user_id == user.id
    ).order_by(Order.updated_at.desc()).all()

    return [
        f"Your order #{o.id} is currently {o.status}"
        for o in orders
    ]

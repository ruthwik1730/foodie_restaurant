from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Order
from app.security import get_current_user
from app.dependencies import role_required
from app.schemas import OrderStatusUpdate

router = APIRouter(prefix="/orders", tags=["Order Status"])


@router.get("/{order_id}")
def track_order(
    order_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    order = db.query(Order).filter(Order.id == order_id, Order.user_id == current_user.id).first()

    if not order:
        raise HTTPException(status_code=404, detail="Order not found")

    return {
        "order_id": order.id,
        "status": order.status,
        "delivery_partner_id": order.delivery_partner_id
    }



@router.put("/{order_id}/status")
def update_status(
    order_id: int,
    data: OrderStatusUpdate,
    db: Session = Depends(get_db),
    current_partner = Depends(role_required("delivery"))
):
    order = db.query(Order).filter(Order.id == order_id).first()

    if not order:
        raise HTTPException(status_code=404, detail="Order not found")

    order.status = data.status
    db.commit()

    return {"message": "Order status updated", "new_status": data.status}
from datetime import datetime

@router.put("/orders/{order_id}/status/{status}")
def update_order_status(order_id: int, status: str, db: Session = Depends(get_db)):
    order = db.query(Order).filter(Order.id == order_id).first()

    if not order:
        raise HTTPException(status_code=404, detail="Order not found")

    order.status = status.upper()

    if status.upper() == "DELIVERED":
        order.delivered_at = datetime.utcnow()

    db.commit()
    return {"message": "Order status updated"}


from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime
from app.database import get_db
from app.models import Order
from app.dependencies import role_required

router = APIRouter(prefix="/delivery", tags=["Delivery"])

@router.post("/deliver/{order_id}")
def mark_delivered(
    order_id: int,
    db: Session = Depends(get_db),
    partner = Depends(role_required("delivery"))
):
    order = db.query(Order).filter(Order.id == order_id).first()

    if not order:
        raise HTTPException(status_code=404, detail="Order not found")

    order.status = "DELIVERED"
    order.delivered_at = datetime.utcnow()  

    db.commit()
    return {"message": "Order delivered successfully"}

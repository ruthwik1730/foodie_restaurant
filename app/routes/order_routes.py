from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session
from datetime import datetime

from app.database import get_db
from app.models import CartItem, MenuItem, Order, DeliveryPartner
from app.schemas import CartCreate
from app.security import get_current_user
from app.dependencies import role_required
from app.rate_limiter import limiter

router = APIRouter()



@router.post("/cart")
def add_to_cart(
    item: CartCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    menu_item = db.query(MenuItem).filter(MenuItem.id == item.menu_item_id).first()
    if not menu_item:
        raise HTTPException(status_code=404, detail="Menu item not found")

    cart_item = db.query(CartItem).filter(
        CartItem.user_id == current_user.id,
        CartItem.menu_item_id == item.menu_item_id
    ).first()

    if cart_item:
        cart_item.quantity += item.quantity
    else:
        cart_item = CartItem(
            user_id=current_user.id,
            menu_item_id=item.menu_item_id,
            quantity=item.quantity
        )
        db.add(cart_item)

    db.commit()
    return {"message": "Item added to cart"}



@router.post("/place")
@limiter.limit("3/minute")
def place_order(
    request: Request,
    db: Session = Depends(get_db),
    current_user=Depends(role_required("user"))
):
    cart_items = db.query(CartItem).filter(
        CartItem.user_id == current_user.id
    ).all()

    if not cart_items:
        raise HTTPException(status_code=400, detail="Cart is empty")

    total = 0
    for item in cart_items:
        menu = db.query(MenuItem).filter(MenuItem.id == item.menu_item_id).first()
        if not menu or menu.stock < item.quantity:
            raise HTTPException(status_code=400, detail="Item out of stock")
        total += menu.price * item.quantity


    partner = db.query(DeliveryPartner).first()
    if not partner:
        raise HTTPException(status_code=400, detail="No delivery partner available")

    order = Order(
        user_id=current_user.id,
        total_price=total,
        status="OUT_FOR_DELIVERY",
        delivery_partner_id=partner.id,
        created_at=datetime.utcnow()
    )

    db.add(order)
    db.commit()
    db.refresh(order)

    
    for item in cart_items:
        menu = db.query(MenuItem).filter(MenuItem.id == item.menu_item_id).first()
        menu.stock -= item.quantity
        db.delete(item)

    db.commit()

    return {
        "order_id": order.id,
        "total_price": order.total_price,
        "status": order.status,
        "delivery_partner": partner.name
    }

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app import models, schemas
from app.dependencies import role_required

router = APIRouter()



@router.post("/{restaurant_id}")
def create_menu_item(
    restaurant_id: int,
    item: schemas.MenuCreate,
    db: Session = Depends(get_db),
    current_user=Depends(role_required("admin"))
):
    restaurant = db.query(models.Restaurant).filter(
        models.Restaurant.id == restaurant_id
    ).first()

    if not restaurant:
        raise HTTPException(status_code=404, detail="Restaurant not found")

    menu_item = models.MenuItem(
        name=item.name,
        description=item.description,
        price=item.price,
        stock=item.stock,
        restaurant_id=restaurant_id
    )

    db.add(menu_item)
    db.commit()
    db.refresh(menu_item)

    return {
        "id": menu_item.id,
        "name": menu_item.name,
        "description": menu_item.description,
        "price": menu_item.price,
        "stock": menu_item.stock,
        "restaurant": restaurant.name
    }



@router.get("/{restaurant_id}")
def get_menu_by_restaurant(
    restaurant_id: int,
    db: Session = Depends(get_db)
):
    items = db.query(models.MenuItem).filter(
        models.MenuItem.restaurant_id == restaurant_id
    ).all()

    return items

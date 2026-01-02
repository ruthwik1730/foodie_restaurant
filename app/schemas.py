from pydantic import BaseModel,EmailStr,ConfigDict
from typing import List, Optional
from enum import Enum
from datetime import datetime
from pydantic import BaseModel

class UserRole(str, Enum):
    USER = "user"
    RESTAURANT = "restaurant"
    ADMIN = "admin"
    DELIVERY = "delivery"
class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str
    role: str

class UserLogin(BaseModel):
    email: str
    password: str

class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    role: str

    model_config = ConfigDict(from_attributes=True)



class MenuItemBase(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    stock: int

class MenuCreate(BaseModel):
    name: str
    price: float
    stock: int
    description:str



class MenuItem(MenuItemBase):
    id: int

    class Config:
        form_mode = True


class RestaurantCreate(BaseModel):
    name: str
    location: str

class Restaurant(BaseModel):
    id: int
    name: str
    location: str
    menu_items: List[MenuItem] = []

    class Config:
        orm_mode = True


class CartCreate(BaseModel):
    menu_item_id: int
    quantity: int

class CartResponse(BaseModel):
    id: int
    menu_item: MenuItem
    quantity: int

    class Config:
        orm_mode = True


class OrderResponse(BaseModel):
    order_id: int
    total_price: float
    status: str
    delivery_partner:  Optional[str] 
    created_at: datetime
    updated_at: datetime  

    class Config:
        from_attributes = True


class ReviewCreate(BaseModel):
    restaurant_id: int
    rating: int
    comment: Optional[str] = None


class ReviewResponse(BaseModel):
    id: int
    user_id: int
    restaurant_id: int
    rating: int
    comment: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True


class AnalyticsSummary(BaseModel):
    total_orders: int
    total_revenue: float


class TopRestaurant(BaseModel):
    restaurant_id: int
    restaurant_name: str
    orders_count: int



class RefreshTokenRequest(BaseModel):
    token: str

from pydantic import BaseModel

class LoginSchema(BaseModel):
    email: str
    password: str

import os
from slowapi import Limiter
from slowapi.util import get_remote_address

IS_TESTING = os.getenv("TESTING") == "1"

limiter = Limiter(
    key_func=get_remote_address,
    enabled=not IS_TESTING   
)

class CartCreate(BaseModel):
    menu_item_id: int
    quantity: int





class ReviewCreate(BaseModel):
    restaurant_id: int
    rating: float
    comment: str

class ReviewResponse(BaseModel):
    id: int
    restaurant_id: int
    rating: float
    comment: str

    class Config:
        from_attributes = True

class OrderStatusUpdate(BaseModel):
    status: str

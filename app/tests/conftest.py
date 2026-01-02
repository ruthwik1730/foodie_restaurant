import os
import pytest
from sqlalchemy import text
from fastapi.testclient import TestClient

from app.main import app
from app.database import Base, engine, SessionLocal
from app.models import User, Restaurant, MenuItem
from app.security import hash_password

os.environ["TESTING"] = "1"


@pytest.fixture(scope="session", autouse=True)
def setup_db():
    
    with engine.begin() as conn:
        conn.execute(text("SET FOREIGN_KEY_CHECKS=0;"))

        
        Base.metadata.drop_all(bind=conn)
        Base.metadata.create_all(bind=conn)

        conn.execute(text("SET FOREIGN_KEY_CHECKS=1;"))

    
    db = SessionLocal()

    user = User(
        name="Test User",
        email="testuser@example.com",
        password=hash_password("test123"),
        role="user",
    )

    admin = User(
        name="Admin",
        email="admin@example.com",
        password=hash_password("admin123"),
        role="admin",
    )

    restaurant = Restaurant(
        name="Test Restaurant",
        location="Test City",
    )

    db.add_all([user, admin, restaurant])
    db.commit()
    db.refresh(restaurant)

    menu = MenuItem(
        name="Burger",
        description="Test Burger",
        price=100,
        stock=10,
        restaurant_id=restaurant.id,
    )

    db.add(menu)
    db.commit()
    db.close()


@pytest.fixture
def client():
    return TestClient(app)

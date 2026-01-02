from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.middleware import SlowAPIMiddleware
from app.rate_limiter import limiter
from slowapi.middleware import SlowAPIMiddleware
from app.routes import order_status_routes
from app.routes.analytics_routes import router as analytics_router
from app.routes import analytics_routes






from app.database import Base, engine
from app.routes import (
    auth_routes,
    restaurant_routes,
    menu_routes,
    order_routes,
    review_routes,
    analytics_routes,
    order_status_routes,
    notification_routes
)

import os

IS_TESTING = os.getenv("TESTING") == "1"


app = FastAPI(
    title="Foodie Restaurant API",
    description="Food Delivery System with JWT, Rate Limiting & Analytics",
    version="1.0.0"
)


limiter = Limiter(
    key_func=get_remote_address,
    enabled=not IS_TESTING  
)

app.state.limiter = limiter
app.add_middleware(SlowAPIMiddleware)


Base.metadata.create_all(bind=engine)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_routes.router, prefix="/auth", tags=["Auth"])
app.include_router(restaurant_routes.router, prefix="/restaurants", tags=["Restaurants"])
app.include_router(menu_routes.router, prefix="/menu", tags=["Menu"])
app.include_router(order_routes.router, prefix="/orders", tags=["Orders"])
app.include_router(review_routes.router, prefix="/reviews", tags=["Reviews"])
app.include_router(analytics_routes.router, prefix="/analytics", tags=["Analytics"])
app.include_router(order_status_routes.router, prefix="/order-status", tags=["Order Status"])
app.include_router(notification_routes.router, prefix="/notifications", tags=["Notifications"])
app.include_router(order_status_routes.router)
app.include_router(analytics_routes.router)


@app.get("/")
def root():
    return {"message": "API running successfully"}
import traceback
from fastapi.responses import JSONResponse
from fastapi.requests import Request

@app.exception_handler(Exception)
async def debug_exception(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={"error": str(exc), "trace": traceback.format_exc()}
    )

from app.routes import review_routes
app.include_router(review_routes.router)

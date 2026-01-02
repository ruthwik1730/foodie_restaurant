from sqlalchemy import Column, Integer, String, ForeignKey, Float, DateTime
from sqlalchemy.orm import relationship
from app.database import Base
from datetime import datetime
class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    delivery_partner_id = Column(Integer, ForeignKey("delivery_partners.id"))
    total_price = Column(Float)
    status = Column(String(30), default="PLACED")

    created_at = Column(DateTime, default=datetime.utcnow)  
    delivered_at = Column(DateTime, nullable=True)

    user = relationship("User")
    delivery_partner = relationship("DeliveryPartner")
    



class CartItem(Base):
    __tablename__ = "cart_items"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"))
    menu_item_id = Column(Integer, ForeignKey("menu_items.id", ondelete="CASCADE"))
    quantity = Column(Integer, default=1)

    menu_item = relationship("MenuItem")


from datetime import datetime

created_at = Column(DateTime, default=datetime.utcnow)
delivered_at = Column(DateTime, nullable=True)


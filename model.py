from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime
from database import Base


class DiscountModel(Base):
    __tablename__ = "discounts"

    id = Column(
        Integer, 
        primary_key=True, 
        index=True
    )

    code = Column(
        String(50), 
        unique=True
    )

    description = Column(
        String(255)
    )

    discount_percent = Column(
        Float
    )

    is_deleted = Column(
        Boolean, 
        default=False
    )
    
    deleted_at = Column(
        DateTime, 
        nullable=True
    )

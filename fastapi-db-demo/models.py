from sqlalchemy import Column, Integer, String, Float, Date, Enum
from .database import Base
import enum


# class BlogDetail(Base):
#     __tablename__='blogs'
#     id = Column(Integer,primary_key=True,index=True)
#     title = Column(String)
#     author = Column(String)
#     body = Column(String)



class CouponType(enum.Enum):
    FLAT_PERCENTAGE = "FLAT_PERCENTAGE"
    QUANTITY = "QUANTITY"


class Coupon(Base):
    __tablename__ = "coupons"

    id = Column(Integer, primary_key=True, index=True)
    coupon_code = Column(String, unique=True, nullable=False)
    description = Column(String)
    coupon_type = Column(Enum(CouponType), nullable=False)
    discount_value = Column(Float, nullable=False)
    min_cap = Column(Float, nullable=True)
    max_cap = Column(Float, nullable=True)
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)
    coupon_metadata = Column(String, nullable=True)

    

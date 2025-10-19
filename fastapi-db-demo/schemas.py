from pydantic import BaseModel
from datetime import date
from enum import Enum

# class BlogBase(BaseModel):
#     title : str
#     author : str
#     body : str

# class BlogDetail(BlogBase):
#     id: int | None = None

#     class Config:
#         orm_mode = True

class CouponType(str, Enum):
    FLAT_PERCENTAGE = "FLAT_PERCENTAGE"
    QUANTITY = "QUANTITY"

class CouponBase(BaseModel):
    coupon_code : str
    description : str
    coupon_type : CouponType
    discount_value : float
    min_cap : float | None = None
    max_cap : float | None = None
    start_date : date
    end_date : date
    coupon_metadata : str | None = None

class CouponDetail(CouponBase):
    id: int | None = None

    class Config:
        orm_mode = True


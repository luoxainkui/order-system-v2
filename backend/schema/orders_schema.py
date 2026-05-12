"""
订单 Schema - 对应前端 types/order.js
Pydantic 请求校验 + 响应序列化
"""
from datetime import datetime
from decimal import Decimal
from typing import Optional

from pydantic import BaseModel, Field


# ══════════════════════════════════════════════
# 子模型
# ══════════════════════════════════════════════

class OrderItemSchema(BaseModel):
    """订单条目 - 对应前端 types/order.js OrderItem"""
    product_name: str = Field(..., alias="productName")
    quantity: int = Field(..., gt=0)
    price: Decimal

    class Config:
        from_attributes = True
        populate_by_name = True


class OrderItemResponse(BaseModel):
    """订单条目响应"""
    id: int
    product_name: str = Field(..., alias="productName")
    quantity: int
    price: float

    class Config:
        from_attributes = True
        populate_by_name = True


# ══════════════════════════════════════════════
# 请求 Schema
# ══════════════════════════════════════════════

class OrderCreateSchema(BaseModel):
    """创建订单 - 对应前端 types/order.js OrderForm"""
    customer_name: str = Field(..., min_length=1, max_length=100, alias="customerName")
    phone: str = Field(..., min_length=1, max_length=20)
    payment_method: str = Field(..., alias="paymentMethod")
    items: list[OrderItemSchema] = Field(..., min_length=1)
    remark: Optional[str] = None
    delivery_address: Optional[str] = Field(None, alias="deliveryAddress")

    class Config:
        populate_by_name = True


class OrderUpdateSchema(BaseModel):
    """更新订单 - 对应前端 types/order.js OrderForm（部分字段可选）"""
    customer_name: Optional[str] = Field(None, min_length=1, max_length=100, alias="customerName")
    phone: Optional[str] = Field(None, min_length=1, max_length=20)
    payment_method: Optional[str] = Field(None, alias="paymentMethod")
    items: Optional[list[OrderItemSchema]] = None
    remark: Optional[str] = None
    delivery_address: Optional[str] = Field(None, alias="deliveryAddress")

    class Config:
        populate_by_name = True


# ══════════════════════════════════════════════
# 响应 Schema
# ══════════════════════════════════════════════

class OrderResponse(BaseModel):
    """订单响应 - 对应前端 types/order.js Order"""
    id: int
    order_no: str = Field(..., alias="orderNo")
    customer_name: str = Field(..., alias="customerName")
    phone: str
    total_amount: float = Field(..., alias="totalAmount")
    status: str
    payment_method: str = Field(..., alias="paymentMethod")
    items: list[OrderItemResponse] = []
    remark: Optional[str] = None
    delivery_address: Optional[str] = Field(None, alias="deliveryAddress")
    created_at: datetime = Field(..., alias="createdAt")

    class Config:
        from_attributes = True
        populate_by_name = True

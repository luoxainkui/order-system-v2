"""
客户 Schema - 对应前端 types/customer.js
"""
from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class CustomerCreateSchema(BaseModel):
    """创建客户 - 对应前端 types/customer.js CustomerForm"""
    name: str = Field(..., min_length=1, max_length=100)
    phone: str = Field(..., min_length=1, max_length=20)
    email: Optional[str] = Field(None, max_length=100)
    company: Optional[str] = Field(None, max_length=100)
    address: Optional[str] = None


class CustomerUpdateSchema(BaseModel):
    """更新客户"""
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    phone: Optional[str] = Field(None, min_length=1, max_length=20)
    email: Optional[str] = Field(None, max_length=100)
    company: Optional[str] = Field(None, max_length=100)
    address: Optional[str] = None


class CustomerResponse(BaseModel):
    """客户响应 - 对应前端 types/customer.js Customer"""
    id: int
    name: str
    phone: str
    email: Optional[str] = None
    company: Optional[str] = None
    total_orders: int = Field(0, alias="totalOrders")
    total_amount: float = Field(0, alias="totalAmount")
    address: Optional[str] = None
    created_at: datetime = Field(..., alias="createdAt")

    class Config:
        from_attributes = True
        populate_by_name = True

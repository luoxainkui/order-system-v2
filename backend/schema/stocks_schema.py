"""
库存 Schema - 对应前端 types/stock.js
"""
from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class StockUpdateSchema(BaseModel):
    """更新库存 - 对应前端 types/stock.js StockForm"""
    current_stock: Optional[int] = Field(None, ge=0)
    safe_stock: Optional[int] = Field(None, ge=0)
    price: Optional[float] = Field(None, gt=0)


class StockResponse(BaseModel):
    """库存响应 - 对应前端 types/stock.js Stock"""
    id: int
    product_name: str = Field(..., alias="productName")
    sku: Optional[str] = None
    product_no: str = Field(..., alias="productNo")
    category: Optional[str] = None
    price: float
    current_stock: int = Field(..., alias="currentStock")
    safe_stock: int = Field(..., alias="safeStock")
    sold_count: int = Field(0, alias="soldCount")
    unit: str = "件"
    stock_level: Optional[str] = Field(None, alias="stockLevel")
    last_in_time: Optional[datetime] = Field(None, alias="lastInTime")
    last_out_time: Optional[datetime] = Field(None, alias="lastOutTime")
    updated_at: Optional[datetime] = Field(None, alias="updatedAt")

    class Config:
        from_attributes = True
        populate_by_name = True

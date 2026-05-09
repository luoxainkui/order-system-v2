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
    product_name: str
    sku: Optional[str] = None
    product_no: str
    category: Optional[str] = None
    price: float
    current_stock: int
    safe_stock: int
    sold_count: int = 0
    unit: str = "件"
    stock_level: Optional[str] = None
    last_in_time: Optional[datetime] = None
    last_out_time: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True
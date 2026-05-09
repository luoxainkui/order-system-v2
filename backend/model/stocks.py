"""
库存模型 — 前端 types/stock.js
====================
"""
from sqlalchemy import Column, DateTime, Integer, Numeric, String

from core.db import Base
from model._mixin import TimestampMixin


class Stock(TimestampMixin, Base):
    """库存表"""
    __tablename__ = "stocks"

    id            = Column(Integer, primary_key=True, autoincrement=True, comment="主键ID")
    product_name  = Column(String(100), nullable=False, comment="商品名称")
    sku           = Column(String(50), comment="SKU编号")
    product_no    = Column(String(50), nullable=False, unique=True, comment="商品编号")
    category      = Column(String(50), comment="分类")
    unit          = Column(String(10), server_default="件", comment="单位")
    price         = Column(Numeric(10, 2), nullable=False, server_default="0", comment="单价")
    current_stock = Column(Integer, nullable=False, server_default="0", comment="当前库存")
    safe_stock    = Column(Integer, nullable=False, server_default="20", comment="安全库存")
    sold_count    = Column(Integer, server_default="0", comment="累计销量")
    last_in_time  = Column(DateTime, comment="最后入库时间")
    last_out_time = Column(DateTime, comment="最后出库时间")

    def __repr__(self):
        return f"<Stock id={self.id!r} product={self.product_name!r}>"
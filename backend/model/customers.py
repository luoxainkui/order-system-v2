"""
客户模型 — 前端 types/customer.js
====================
"""
from sqlalchemy import Column, Integer, Numeric, String, Text

from core.db import Base
from model._mixin import TimestampMixin


class Customer(TimestampMixin, Base):
    """客户表"""
    __tablename__ = "customers"

    id           = Column(Integer, primary_key=True, autoincrement=True, comment="主键ID")
    name         = Column(String(100), nullable=False, comment="客户姓名")
    phone        = Column(String(20), nullable=False, comment="手机号")
    email        = Column(String(100), comment="邮箱")
    company      = Column(String(100), comment="公司名称")
    total_orders = Column(Integer, server_default="0", comment="累计订单数")
    total_amount = Column(Numeric(12, 2), server_default="0", comment="累计消费金额")
    address      = Column(Text, comment="地址")

    def __repr__(self):
        return f"<Customer id={self.id!r} name={self.name!r}>"
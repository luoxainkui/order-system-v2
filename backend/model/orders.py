"""
订单模型 — 前端 types/order.js
====================
"""
from sqlalchemy import Column, ForeignKey, Integer, Numeric, String, Text, UniqueConstraint
from sqlalchemy.orm import relationship

from core.db import Base
from model._mixin import TimestampMixin


class Order(TimestampMixin, Base):
    """订单主表"""
    __tablename__ = "orders"

    id               = Column(Integer, primary_key=True, autoincrement=True, comment="主键ID")
    order_no         = Column(String(50), unique=True, nullable=False, comment="订单编号")
    customer_name    = Column(String(100), nullable=False, comment="客户姓名")
    phone            = Column(String(20), nullable=False, comment="手机号")
    total_amount     = Column(Numeric(10, 2), nullable=False, server_default="0", comment="总金额")
    status           = Column(String(20), nullable=False, server_default="pending", comment="pending|processing|shipped|completed|cancelled")
    payment_method   = Column(String(20), nullable=False, comment="wechat|alipay|card")
    remark           = Column(Text, comment="备注")
    delivery_address = Column(String(255), comment="收货地址")

    items = relationship("OrderItem", back_populates="order", cascade="all, delete-orphan", lazy="selectin")

    __table_args__ = (UniqueConstraint("order_no", name="uq_order_no"),)

    def __repr__(self):
        return f"<Order id={self.id!r} order_no={self.order_no!r}>"


class OrderItem(Base):
    """订单明细"""
    __tablename__ = "order_items"

    id           = Column(Integer, primary_key=True, autoincrement=True, comment="主键ID")
    order_id     = Column(Integer, ForeignKey("orders.id"), nullable=False, index=True, comment="订单ID")
    product_name = Column(String(100), nullable=False, comment="商品名称")
    quantity     = Column(Integer, nullable=False, comment="数量")
    price        = Column(Numeric(10, 2), nullable=False, comment="单价")

    order = relationship("Order", back_populates="items")

    def __repr__(self):
        return f"<OrderItem id={self.id!r} product={self.product_name!r} qty={self.quantity!r}>"
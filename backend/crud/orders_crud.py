"""
订单 CRUD - 对应 model/orders.py
"""
from model.orders import Order, OrderItem


def get_list(db, *, page=1, size=10, keyword="", status=""):
    """
    订单分页列表 + 搜索
    返回: { "list": [...], "page": int, "size": int, "total": int, "totalPages": int }
    """
    pass


def get_by_id(db, order_id):
    """获取单个订单（含 items）"""
    pass


def create(db, data):
    """创建订单（含 items）"""
    pass


def update(db, order_id, data):
    """更新订单"""
    pass


def delete(db, order_id):
    """删除订单"""
    pass
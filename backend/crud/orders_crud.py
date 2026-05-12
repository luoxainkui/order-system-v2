"""
订单 CRUD - 对应前端 types/order.js 与 model/orders.py
"""
from math import ceil

from sqlalchemy.orm import joinedload

from model.orders import Order, OrderItem


def get_page(db, *, page: int = 1, size: int = 10, keyword: str = "", status: str = ""):
    """订单分页列表 + 搜索（含 items 预加载）"""
    query = db.query(Order).filter(Order.is_delete == 0)

    if keyword:
        query = query.filter(
            (Order.order_no.ilike(f"%{keyword}%"))
            | (Order.customer_name.ilike(f"%{keyword}%"))
            | (Order.phone.ilike(f"%{keyword}%"))
        )
    if status:
        query = query.filter(Order.status == status)

    total = query.count()
    total_pages = ceil(total / size) if total else 1

    orders = (
        query.options(joinedload(Order.items))
        .order_by(Order.created_at.desc())
        .offset((page - 1) * size)
        .limit(size)
        .all()
    )

    return {
        "list": orders,
        "page": page,
        "size": size,
        "total": total,
        "totalPages": total_pages,
    }


def get_by_id(db, order_id: int):
    """获取单个订单（含 items）"""
    return (
        db.query(Order)
        .options(joinedload(Order.items))
        .filter(Order.id == order_id, Order.is_delete == 0)
        .first()
    )


def create(db, data: dict):
    """创建订单（含 items）"""
    items_data = data.pop("items", [])
    order = Order(**data)
    db.add(order)
    db.flush()  # 获取 order.id

    for item_dict in items_data:
        item = OrderItem(order_id=order.id, **item_dict)
        db.add(item)

    db.commit()
    db.refresh(order)
    return order


def update(db, order_id: int, data: dict):
    """更新订单"""
    items_data = data.pop("items", None)
    order = get_by_id(db, order_id)
    if not order:
        return None

    for key, value in data.items():
        if value is not None:
            setattr(order, key, value)

    if items_data is not None:
        # 删除旧 items 再插入新的
        db.query(OrderItem).filter(OrderItem.order_id == order_id).delete()
        for item_dict in items_data:
            item = OrderItem(order_id=order_id, **item_dict)
            db.add(item)

    db.commit()
    db.refresh(order)
    return order


def delete(db, order_id: int):
    """软删除订单"""
    order = get_by_id(db, order_id)
    if not order:
        return False
    order.is_delete = 1
    db.commit()
    return True
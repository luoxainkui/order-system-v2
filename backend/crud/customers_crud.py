"""
客户 CRUD - 对应前端 types/customer.js 与 model/customers.py
"""
from math import ceil

from model.customers import Customer


def get_page(db, *, page: int = 1, size: int = 10, keyword: str = ""):
    """客户分页列表 + 搜索"""
    query = db.query(Customer).filter(Customer.is_delete == 0)

    if keyword:
        query = query.filter(
            (Customer.name.ilike(f"%{keyword}%"))
            | (Customer.phone.ilike(f"%{keyword}%"))
        )

    total = query.count()
    total_pages = ceil(total / size) if total else 1

    customers = (
        query.order_by(Customer.created_at.desc())
        .offset((page - 1) * size)
        .limit(size)
        .all()
    )

    return {
        "list": customers,
        "page": page,
        "size": size,
        "total": total,
        "totalPages": total_pages,
    }


def get_by_id(db, customer_id: int):
    """获取单个客户"""
    return (
        db.query(Customer)
        .filter(Customer.id == customer_id, Customer.is_delete == 0)
        .first()
    )


def create(db, data: dict):
    """创建客户"""
    customer = Customer(**data)
    db.add(customer)
    db.commit()
    db.refresh(customer)
    return customer


def update(db, customer_id: int, data: dict):
    """更新客户"""
    customer = get_by_id(db, customer_id)
    if not customer:
        return None

    for key, value in data.items():
        if value is not None:
            setattr(customer, key, value)

    db.commit()
    db.refresh(customer)
    return customer


def delete(db, customer_id: int):
    """软删除客户"""
    customer = get_by_id(db, customer_id)
    if not customer:
        return False
    customer.is_delete = 1
    db.commit()
    return True
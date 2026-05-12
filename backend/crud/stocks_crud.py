"""
库存 CRUD - 对应前端 types/stock.js 与 model/stocks.py
"""
from math import ceil

from model.stocks import Stock


def get_page(db, *, page: int = 1, size: int = 10, keyword: str = "", category: str = ""):
    """库存分页列表 + 搜索 + 分类筛选"""
    query = db.query(Stock).filter(Stock.is_delete == 0)

    if keyword:
        query = query.filter(
            (Stock.product_name.ilike(f"%{keyword}%"))
            | (Stock.product_no.ilike(f"%{keyword}%"))
        )
    if category:
        query = query.filter(Stock.category == category)

    total = query.count()
    total_pages = ceil(total / size) if total else 1

    stocks = (
        query.order_by(Stock.updated_at.desc())
        .offset((page - 1) * size)
        .limit(size)
        .all()
    )

    return {
        "list": stocks,
        "page": page,
        "size": size,
        "total": total,
        "totalPages": total_pages,
    }


def get_by_id(db, stock_id: int):
    """获取单个库存"""
    return (
        db.query(Stock)
        .filter(Stock.id == stock_id, Stock.is_delete == 0)
        .first()
    )


def update(db, stock_id: int, data: dict):
    """更新库存"""
    stock = get_by_id(db, stock_id)
    if not stock:
        return None

    for key, value in data.items():
        if value is not None:
            setattr(stock, key, value)

    db.commit()
    db.refresh(stock)
    return stock
"""
报表 CRUD - 对应前端 types/report.js（纯聚合查询）
"""
from datetime import date, timedelta

from sqlalchemy import func

from model.orders import Order


def get_sales_report(db, days: int = 7):
    """
    销售报表聚合 - 返回近 N 天数据
    包含：总收入、总订单数、客单价、增长率、每日收入图、分类占比图
    """
    end_date = date.today()
    start_date = end_date - timedelta(days=days)

    # 总共多少钱（含已发货/已完成订单）
    total = (
        db.query(func.coalesce(func.sum(Order.total_amount), 0))
        .filter(
            Order.is_delete == 0,
            Order.status.in_(["shipped", "completed", "processing"]),
        )
        .scalar()
    )
    total_orders = (
        db.query(func.count(Order.id))
        .filter(Order.is_delete == 0)
        .scalar()
    )

    avg_order_value = float(total) / total_orders if total_orders else 0.0

    # 近 30 天收入 → 增长率
    month_start = end_date - timedelta(days=30)
    recent_revenue = (
        db.query(func.coalesce(func.sum(Order.total_amount), 0))
        .filter(
            Order.is_delete == 0,
            Order.created_at >= month_start,
            Order.status.in_(["shipped", "completed", "processing"]),
        )
        .scalar()
    )
    prev_revenue = (
        db.query(func.coalesce(func.sum(Order.total_amount), 0))
        .filter(
            Order.is_delete == 0,
            Order.created_at < month_start,
            Order.status.in_(["shipped", "completed", "processing"]),
        )
        .scalar()
    )
    growth_rate = (
        round(float(recent_revenue - prev_revenue) / float(prev_revenue) * 100, 1)
        if prev_revenue
        else 0.0
    )

    # 每日收入图
    dates = []
    values = []
    for i in range(days - 1, -1, -1):
        d = end_date - timedelta(days=i)
        day_revenue = (
            db.query(func.coalesce(func.sum(Order.total_amount), 0))
            .filter(
                Order.is_delete == 0,
                func.date(Order.created_at) == d,
                Order.status.in_(["shipped", "completed", "processing"]),
            )
            .scalar()
        )
        dates.append(d.strftime("%m-%d"))
        values.append(float(day_revenue))

    # 分类占比图（按 payment_method 近似代表分类）
    category_rows = (
        db.query(Order.payment_method, func.count(Order.id))
        .filter(Order.is_delete == 0)
        .group_by(Order.payment_method)
        .all()
    )
    category_names = [r[0] for r in category_rows]
    category_values = [r[1] for r in category_rows]

    return {
        "totalRevenue": float(total),
        "totalOrders": total_orders,
        "avgOrderValue": round(avg_order_value, 2),
        "growthRate": growth_rate,
        "revenueChart": {"dates": dates, "values": values},
        "categoryChart": {"names": category_names, "values": category_values},
    }
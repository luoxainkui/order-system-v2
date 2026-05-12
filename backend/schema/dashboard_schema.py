"""
仪表盘 Schema - 对应前端 types/dashboard.js
"""
from pydantic import BaseModel, Field


class DashboardStatsResponse(BaseModel):
    """仪表盘统计 - 对应前端 types/dashboard.js DashboardStats"""
    today_orders: int = Field(..., alias="todayOrders")
    total_revenue: str = Field(..., alias="totalRevenue")
    total_customers: int = Field(..., alias="totalCustomers")
    warning_stock: int = Field(..., alias="warningStock")

    class Config:
        populate_by_name = True
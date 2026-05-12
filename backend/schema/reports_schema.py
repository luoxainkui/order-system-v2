"""
报表 Schema - 对应前端 types/report.js
纯聚合查询，无 model 层
"""
from pydantic import BaseModel, Field


class ChartData(BaseModel):
    """图表数据 - 对应前端 types/report.js ChartData"""
    dates: list[str]
    values: list[float]


class CategoryChart(BaseModel):
    """分类统计 - 对应前端 types/report.js CategoryChart"""
    names: list[str]
    values: list[float]


class SalesReportResponse(BaseModel):
    """销售报表响应 - 对应前端 types/report.js SalesReport"""
    total_revenue: float = Field(..., alias="totalRevenue")
    total_orders: int = Field(..., alias="totalOrders")
    avg_order_value: float = Field(..., alias="avgOrderValue")
    growth_rate: float = Field(..., alias="growthRate")
    revenue_chart: ChartData = Field(..., alias="revenueChart")
    category_chart: CategoryChart = Field(..., alias="categoryChart")

    class Config:
        populate_by_name = True

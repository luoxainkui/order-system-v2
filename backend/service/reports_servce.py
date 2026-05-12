"""
报表 Service - 对应前端 types/report.js
"""
from core.logger import log_service
from schema.reports_schema import SalesReportResponse, ChartData, CategoryChart
from crud import reports_crud


@log_service("查询销售报表")
def get_sales_report(db, days: int = 7):
    data = reports_crud.get_sales_report(db, days=days)
    return SalesReportResponse(
        totalRevenue=data["totalRevenue"],
        totalOrders=data["totalOrders"],
        avgOrderValue=data["avgOrderValue"],
        growthRate=data["growthRate"],
        revenueChart=ChartData(**data["revenueChart"]),
        categoryChart=CategoryChart(**data["categoryChart"]),
    )
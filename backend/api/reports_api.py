"""
报表 API - 对应前端 types/report.js + api/index.js
"""
from fastapi import APIRouter, Depends, Query

from core.db import get_db
from schema.common_schema import ApiResponse
from service import reports_servce

router = APIRouter()


@router.get("/sales")
def get_sales_report(days: int = Query(7, ge=1, le=365), db=Depends(get_db)):
    data = reports_servce.get_sales_report(db, days=days)
    return ApiResponse(code=200, data=data)
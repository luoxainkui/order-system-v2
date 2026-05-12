"""
库存 API - 对应前端 types/stock.js + api/index.js
"""
from fastapi import APIRouter, Depends, Query

from core.db import get_db
from schema.stocks_schema import StockUpdateSchema
from schema.common_schema import ApiResponse
from service import stocks_servce

router = APIRouter()


@router.get("")
def list_stocks(
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1, le=100),
    keyword: str = Query(""),
    category: str = Query(""),
    db=Depends(get_db),
):
    data = stocks_servce.list_stocks(db, page=page, size=size, keyword=keyword, category=category)
    return ApiResponse(code=200, data=data)


@router.get("/{stock_id}")
def get_stock(stock_id: int, db=Depends(get_db)):
    stock = stocks_servce.get_stock(db, stock_id)
    return ApiResponse(code=200, data=stock)


@router.put("/{stock_id}")
def update_stock(stock_id: int, schema: StockUpdateSchema, db=Depends(get_db)):
    stock = stocks_servce.update_stock(db, stock_id, schema)
    return ApiResponse(code=200, msg="修改成功", data=stock)
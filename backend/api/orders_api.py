"""
订单 API - 对应前端 types/order.js + api/index.js
"""
from fastapi import APIRouter, Depends, Query

from core.db import get_db
from schema.orders_schema import OrderCreateSchema, OrderUpdateSchema
from schema.common_schema import ApiResponse
from service import orders_servce

router = APIRouter()


@router.get("")
def list_orders(
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1, le=100),
    keyword: str = Query(""),
    status: str = Query(""),
    db=Depends(get_db),
):
    data = orders_servce.list_orders(db, page=page, size=size, keyword=keyword, status=status)
    return ApiResponse(code=200, data=data)


@router.get("/{order_id}")
def get_order(order_id: int, db=Depends(get_db)):
    order = orders_servce.get_order(db, order_id)
    return ApiResponse(code=200, data=order)


@router.post("")
def create_order(schema: OrderCreateSchema, db=Depends(get_db)):
    order = orders_servce.create_order(db, schema)
    return ApiResponse(code=200, msg="创建成功", data=order)


@router.put("/{order_id}")
def update_order(order_id: int, schema: OrderUpdateSchema, db=Depends(get_db)):
    order = orders_servce.update_order(db, order_id, schema)
    return ApiResponse(code=200, msg="修改成功", data=order)


@router.delete("/{order_id}")
def delete_order(order_id: int, db=Depends(get_db)):
    orders_servce.delete_order(db, order_id)
    return ApiResponse(code=200, msg="删除成功")
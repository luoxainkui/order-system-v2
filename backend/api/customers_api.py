"""
客户 API - 对应前端 types/customer.js + api/index.js
"""
from fastapi import APIRouter, Depends, Query

from core.db import get_db
from schema.customers_schema import CustomerCreateSchema, CustomerUpdateSchema
from schema.common_schema import ApiResponse
from service import customers_servce

router = APIRouter()


@router.get("")
def list_customers(
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1, le=100),
    keyword: str = Query(""),
    db=Depends(get_db),
):
    data = customers_servce.list_customers(db, page=page, size=size, keyword=keyword)
    return ApiResponse(code=200, data=data)


@router.get("/{customer_id}")
def get_customer(customer_id: int, db=Depends(get_db)):
    customer = customers_servce.get_customer(db, customer_id)
    return ApiResponse(code=200, data=customer)


@router.post("")
def create_customer(schema: CustomerCreateSchema, db=Depends(get_db)):
    customer = customers_servce.create_customer(db, schema)
    return ApiResponse(code=200, msg="创建成功", data=customer)


@router.put("/{customer_id}")
def update_customer(customer_id: int, schema: CustomerUpdateSchema, db=Depends(get_db)):
    customer = customers_servce.update_customer(db, customer_id, schema)
    return ApiResponse(code=200, msg="修改成功", data=customer)


@router.delete("/{customer_id}")
def delete_customer(customer_id: int, db=Depends(get_db)):
    customers_servce.delete_customer(db, customer_id)
    return ApiResponse(code=200, msg="删除成功")
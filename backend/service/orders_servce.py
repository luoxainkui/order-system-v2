"""
订单 Service - 对应前端 types/order.js
"""
from core.logger import log_service
from core.exception import NotFoundException, BadRequestException
from schema.orders_schema import OrderCreateSchema, OrderUpdateSchema, OrderResponse
from crud import orders_crud


@log_service("查询订单列表")
def list_orders(db, page: int = 1, size: int = 10, keyword: str = "", status: str = ""):
    page_data = orders_crud.get_page(db, page=page, size=size, keyword=keyword, status=status)
    page_data["list"] = [_to_response(o) for o in page_data["list"]]
    return page_data


@log_service("查询订单详情")
def get_order(db, order_id: int):
    order = orders_crud.get_by_id(db, order_id)
    if not order:
        raise NotFoundException("订单不存在")
    return _to_response(order)


@log_service("创建订单")
def create_order(db, schema: OrderCreateSchema):
    data = schema.model_dump(by_alias=False)
    if not data.get("items"):
        raise BadRequestException("订单必须包含至少一个商品")
    order = orders_crud.create(db, data)
    return _to_response(order)


@log_service("更新订单")
def update_order(db, order_id: int, schema: OrderUpdateSchema):
    data = schema.model_dump(by_alias=False, exclude_unset=True)
    order = orders_crud.update(db, order_id, data)
    if not order:
        raise NotFoundException("订单不存在")
    return _to_response(order)


@log_service("删除订单")
def delete_order(db, order_id: int):
    ok = orders_crud.delete(db, order_id)
    if not ok:
        raise NotFoundException("订单不存在")
    return ok


def _to_response(order) -> OrderResponse:
    return OrderResponse.model_validate(order)
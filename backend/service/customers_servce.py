"""
客户 Service - 对应前端 types/customer.js
"""
from core.logger import log_service
from core.exception import NotFoundException
from schema.customers_schema import CustomerCreateSchema, CustomerUpdateSchema, CustomerResponse
from crud import customers_crud


@log_service("查询客户列表")
def list_customers(db, page: int = 1, size: int = 10, keyword: str = ""):
    page_data = customers_crud.get_page(db, page=page, size=size, keyword=keyword)
    page_data["list"] = [_to_response(c) for c in page_data["list"]]
    return page_data


@log_service("查询客户详情")
def get_customer(db, customer_id: int):
    customer = customers_crud.get_by_id(db, customer_id)
    if not customer:
        raise NotFoundException("客户不存在")
    return _to_response(customer)


@log_service("创建客户")
def create_customer(db, schema: CustomerCreateSchema):
    data = schema.model_dump(by_alias=False)
    customer = customers_crud.create(db, data)
    return _to_response(customer)


@log_service("更新客户")
def update_customer(db, customer_id: int, schema: CustomerUpdateSchema):
    data = schema.model_dump(by_alias=False, exclude_unset=True)
    customer = customers_crud.update(db, customer_id, data)
    if not customer:
        raise NotFoundException("客户不存在")
    return _to_response(customer)


@log_service("删除客户")
def delete_customer(db, customer_id: int):
    ok = customers_crud.delete(db, customer_id)
    if not ok:
        raise NotFoundException("客户不存在")
    return ok


def _to_response(customer) -> CustomerResponse:
    return CustomerResponse.model_validate(customer)
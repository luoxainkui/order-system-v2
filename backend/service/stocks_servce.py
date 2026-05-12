"""
库存 Service - 对应前端 types/stock.js
"""
from core.logger import log_service
from core.exception import NotFoundException
from schema.stocks_schema import StockUpdateSchema, StockResponse
from crud import stocks_crud


@log_service("查询库存列表")
def list_stocks(db, page: int = 1, size: int = 10, keyword: str = "", category: str = ""):
    page_data = stocks_crud.get_page(db, page=page, size=size, keyword=keyword, category=category)
    page_data["list"] = [_to_response(s) for s in page_data["list"]]
    return page_data


@log_service("查询库存详情")
def get_stock(db, stock_id: int):
    stock = stocks_crud.get_by_id(db, stock_id)
    if not stock:
        raise NotFoundException("库存不存在")
    return _to_response(stock)


@log_service("更新库存")
def update_stock(db, stock_id: int, schema: StockUpdateSchema):
    data = schema.model_dump(by_alias=False, exclude_unset=True)
    stock = stocks_crud.update(db, stock_id, data)
    if not stock:
        raise NotFoundException("库存不存在")
    return _to_response(stock)


def _to_response(stock) -> StockResponse:
    return StockResponse.model_validate(stock)
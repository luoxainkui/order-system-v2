"""
系统设置 Service - 对应前端 types/setting.js
"""
from core.logger import log_service
from schema.settings_schema import SettingsUpdateSchema, SettingsResponse
from crud import settings_crud


@log_service("查询系统设置")
def get_settings(db):
    settings = settings_crud.get(db)
    return _to_response(settings)


@log_service("更新系统设置")
def update_settings(db, schema: SettingsUpdateSchema):
    data = schema.model_dump(by_alias=False, exclude_unset=True)
    settings = settings_crud.update(db, data)
    return _to_response(settings)


def _to_response(settings) -> SettingsResponse:
    return SettingsResponse.model_validate(settings)
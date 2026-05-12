"""
系统设置 API - 对应前端 types/setting.js + api/index.js
"""
from fastapi import APIRouter, Depends

from core.db import get_db
from schema.settings_schema import SettingsUpdateSchema
from schema.common_schema import ApiResponse
from service import settings_servce

router = APIRouter()


@router.get("")
def get_settings(db=Depends(get_db)):
    settings = settings_servce.get_settings(db)
    return ApiResponse(code=200, data=settings)


@router.put("")
def update_settings(schema: SettingsUpdateSchema, db=Depends(get_db)):
    settings = settings_servce.update_settings(db, schema)
    return ApiResponse(code=200, msg="保存成功", data=settings)
"""
系统设置 Schema - 对应前端 types/setting.js
"""
from typing import Optional

from pydantic import BaseModel, Field


class SettingsUpdateSchema(BaseModel):
    """更新设置 - 对应前端 types/setting.js SettingsForm"""
    site_name: Optional[str] = Field(None, max_length=100, alias="siteName")
    logo: Optional[str] = Field(None, max_length=255)
    contact_phone: Optional[str] = Field(None, max_length=20, alias="contactPhone")
    contact_email: Optional[str] = Field(None, max_length=100, alias="contactEmail")
    order_auto_confirm_hours: Optional[int] = Field(None, ge=0, alias="orderAutoConfirmHours")
    low_stock_alert: Optional[bool] = Field(None, alias="lowStockAlert")
    low_stock_threshold: Optional[int] = Field(None, ge=0, alias="lowStockThreshold")
    sms_notify: Optional[bool] = Field(None, alias="smsNotify")
    email_notify: Optional[bool] = Field(None, alias="emailNotify")
    maintenance_mode: Optional[bool] = Field(None, alias="maintenanceMode")

    class Config:
        populate_by_name = True


class SettingsResponse(BaseModel):
    """设置响应 - 对应前端 types/setting.js SystemSettings"""
    id: int
    site_name: str = ""
    logo: str = ""
    contact_phone: str = ""
    contact_email: str = ""
    order_auto_confirm_hours: int = 48
    low_stock_alert: bool = True
    low_stock_threshold: int = 20
    sms_notify: bool = False
    email_notify: bool = False
    maintenance_mode: bool = False

    class Config:
        from_attributes = True
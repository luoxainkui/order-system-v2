"""
系统设置模型 — 前端 types/setting.js（单行表）
====================
"""
from sqlalchemy import Boolean, Column, Integer, String

from core.db import Base


class Settings(Base):
    """系统设置"""
    __tablename__ = "settings"

    id                       = Column(Integer, primary_key=True, autoincrement=True, comment="主键ID")
    site_name                = Column(String(100), server_default="订单管理系统", comment="站点名称")
    logo                     = Column(String(255), server_default="", comment="Logo URL")
    contact_phone            = Column(String(20), server_default="", comment="联系电话")
    contact_email            = Column(String(100), server_default="", comment="联系邮箱")
    order_auto_confirm_hours = Column(Integer, server_default="48", comment="订单自动确认小时")
    low_stock_alert          = Column(Boolean, server_default="true", comment="低库存预警")
    low_stock_threshold      = Column(Integer, server_default="20", comment="低库存阈值")
    sms_notify               = Column(Boolean, server_default="false", comment="短信通知")
    email_notify             = Column(Boolean, server_default="false", comment="邮件通知")
    maintenance_mode         = Column(Boolean, server_default="false", comment="维护模式")

    def __repr__(self):
        return f"<Settings id={self.id!r} site={self.site_name!r}>"
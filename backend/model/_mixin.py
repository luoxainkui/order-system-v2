"""模型 Mixin — 公共时间戳与软删除"""
from datetime import datetime

from sqlalchemy import Column, DateTime, Integer


class TimestampMixin:
    is_delete  = Column(Integer, default=0, comment="软删除标记")
    created_at = Column(DateTime, default=datetime.now, comment="创建时间")
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now, comment="更新时间")
    delete_time = Column(DateTime, comment="删除时间")
"""
系统设置 CRUD - 对应前端 types/setting.js 与 model/settings.py（单行表）
"""
from model.settings import Settings


def get(db):
    """获取系统设置（取第一条，不存在则创建默认行）"""
    settings = db.query(Settings).first()
    if not settings:
        settings = Settings()
        db.add(settings)
        db.commit()
        db.refresh(settings)
    return settings


def update(db, data: dict):
    """更新系统设置"""
    settings = get(db)
    for key, value in data.items():
        if value is not None:
            setattr(settings, key, value)
    db.commit()
    db.refresh(settings)
    return settings
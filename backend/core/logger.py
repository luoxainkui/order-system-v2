"""
统一日志配置 & Service 装饰器
"""
import functools
import logging
import os
import traceback
from datetime import datetime

from core.exception import AppException


# ══════════════════════════════════════════════
# 初始化
# ══════════════════════════════════════════════

def setup_logging():
    """初始化应用日志"""
    level = logging.DEBUG if os.getenv("APP_DEBUG", "false").lower() == "true" else logging.INFO
    fmt = "%(asctime)s [%(levelname)s] %(name)s - %(message)s"
    logging.basicConfig(level=level, format=fmt)
    logging.getLogger("sqlalchemy.engine").setLevel(logging.WARNING)
    logging.getLogger("uvicorn.access").setLevel(logging.WARNING)


# ══════════════════════════════════════════════
# 装饰器内辅助函数
# ══════════════════════════════════════════════

def _filter_params(kwargs, exclude=("db",)):
    """过滤 db 等内部参数"""
    return {k: v for k, v in kwargs.items() if k not in exclude}


def _summarize_bool(result):
    return "操作成功" if result else "操作失败"


def _summarize_dict(result):
    if "list" in result:
        return f"返回 {len(result['list'])} 条记录, 共 {result.get('total', '?')} 条"
    if "totalRevenue" in result:
        return f"总收入={result['totalRevenue']} 总订单={result['totalOrders']}"
    return f"返回字段: {list(result.keys())}"


def _summarize_list(result):
    return f"返回 {len(result)} 条记录"


def _summarize_object(result):
    if hasattr(result, "id"):
        return f"记录 id={getattr(result, 'id', '?')}"
    return "执行成功"


def _summarize(result):
    """根据返回值类型，生成摘要描述"""
    _dispatch = {
        bool:        _summarize_bool,
        dict:        _summarize_dict,
        list:        _summarize_list,
        type(None):  lambda _: "返回 None",
    }
    handler = _dispatch.get(type(result), _summarize_object)
    return handler(result)


def _format_elapsed(start):
    elapsed = (datetime.now() - start).total_seconds() * 1000
    return f" 耗时: {elapsed:.1f}ms"


# ══════════════════════════════════════════════
# log_service 装饰器
# ══════════════════════════════════════════════

class log_service:
    """
    Service 层日志装饰器

    用法:
        @log_service("查询订单列表")
        def list_orders(db, page=1, size=10, keyword="", status=""):
            ...

        @log_service()
        def get_order(db, order_id):
            ...
    """

    def __init__(self, name: str = ""):
        self.name = name

    def __call__(self, func):
        op_name = self.name or func.__name__
        inner_logger = logging.getLogger(func.__module__)

        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            safe = _filter_params(kwargs)
            start = datetime.now()

            _log_enter(inner_logger, op_name, safe)

            try:
                result = func(*args, **kwargs)
                _log_success(inner_logger, op_name, result, start)
                return result
            except AppException:
                _log_business_error(inner_logger, op_name, start)
                raise
            except Exception as e:
                _log_system_error(inner_logger, op_name, e, start)
                raise

        return wrapper


# ══════════════════════════════════════════════
# 日志输出函数
# ══════════════════════════════════════════════

def _log_enter(logger, op_name, params):
    if params:
        logger.info(f"[{op_name}] ▶ 入参: {params}")
    else:
        logger.debug(f"[{op_name}] ▶ 开始")


def _log_success(logger, op_name, result, start):
    summary = _summarize(result)
    logger.info(f"[{op_name}] ✔ {summary}{_format_elapsed(start)}")


def _log_business_error(logger, op_name, start):
    logger.warning(f"[{op_name}] ✘ 业务异常{_format_elapsed(start)}")


def _log_system_error(logger, op_name, error, start):
    logger.error(
        f"[{op_name}] ✘ 未知异常: {error}{_format_elapsed(start)}\n{traceback.format_exc()}"
    )


# ══════════════════════════════════════════════
# 快捷函数
# ══════════════════════════════════════════════

def auto_log(func):
    """快捷装饰器：自动使用函数名作为操作名称"""
    return log_service(name=func.__name__)(func)
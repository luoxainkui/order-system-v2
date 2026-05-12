"""
通用 Schema — 统一响应 / 分页 / 用户上下文 / 日志 / 异常处理
"""
import logging
import traceback
from datetime import datetime
from typing import Any, Generic, Optional, TypeVar, List as ListType

from pydantic import BaseModel, Field

# ============================================================
# 日志配置
# ============================================================
logger = logging.getLogger("order-system")


# ============================================================
# 用户上下文
# ============================================================
class UserContext(BaseModel):
    """从请求头 / JWT 中解析的用户身份"""

    user_id: int = Field(default=0, alias="X-User-Id")
    username: str = Field(default="anonymous", alias="X-Username")
    role: str = Field(default="guest", alias="X-Role")

    class Config:
        populate_by_name = True  # 支持 alias 传入


def get_user_from_headers(headers: dict) -> UserContext:
    """从请求 headers 提取用户信息（供 Depends 使用）"""
    return UserContext(
        user_id=int(headers.get("x-user-id", 0)),
        username=headers.get("x-username", "anonymous"),
        role=headers.get("x-role", "guest"),
    )


# ============================================================
# 统一 API 响应
# ============================================================
T = TypeVar("T")


class ApiResponse(BaseModel, Generic[T]):
    """统一响应体 — 对齐前端 types/common.js 中的 ApiResponse"""

    code: int = Field(default=200, description="状态码 200=成功 4xx=客户端错误 5xx=服务端错误")
    msg: str = Field(default="success", description="提示消息")
    data: T | None = Field(default=None, description="响应数据")
    timestamp: str = Field(
        default_factory=lambda: datetime.now().isoformat(),
        description="响应时间戳",
    )
    trace_id: str = Field(default="", description="链路追踪 ID")


# ============================================================
# 分页响应
# ============================================================
class PageResult(BaseModel, Generic[T]):
    """分页结果 — 对齐前端 types/common.js 中的 PageResult"""

    list: ListType[T] = Field(default_factory=list)
    page: int = Field(default=1)
    size: int = Field(default=10)
    total: int = Field(default=0)
    totalPages: int = Field(default=0)


# ============================================================
# 统一异常处理（从 core.exception 重导出，方便 schema 使用）
# ============================================================
from core.exception import AppException, NotFoundException, BadRequestException, UnauthorizedException, ForbiddenException  # noqa: E402, F401


# ============================================================
# 统一异常处理器（供 FastAPI 注册）
# ============================================================
def register_exception_handlers(app):
    """在 FastAPI app 上注册全局异常处理器"""

    @app.exception_handler(AppException)
    async def app_exception_handler(request, exc: AppException):
        logger.warning(f"[AppException] code={exc.code} msg={exc.msg} path={request.url.path}")
        return ApiResponse(code=exc.code, msg=exc.msg).model_dump()

    @app.exception_handler(Exception)
    async def global_exception_handler(request, exc: Exception):
        tb = traceback.format_exc()
        logger.error(f"[UnhandledException] path={request.url.path}\n{tb}")
        return ApiResponse(code=500, msg=f"服务器内部错误: {str(exc)}").model_dump()
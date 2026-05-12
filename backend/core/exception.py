"""
统一异常体系
"""
import logging

logger = logging.getLogger("order-system")


class AppException(Exception):
    """业务异常基类"""

    def __init__(self, code: int = 400, msg: str = "业务异常"):
        self.code = code
        self.msg = msg
        super().__init__(msg)


class NotFoundException(AppException):
    """资源不存在 404"""

    def __init__(self, msg: str = "资源不存在"):
        super().__init__(code=404, msg=msg)


class BadRequestException(AppException):
    """参数错误 400"""

    def __init__(self, msg: str = "参数错误"):
        super().__init__(code=400, msg=msg)


class UnauthorizedException(AppException):
    """未授权 401"""

    def __init__(self, msg: str = "未授权"):
        super().__init__(code=401, msg=msg)


class ForbiddenException(AppException):
    """无权限 403"""

    def __init__(self, msg: str = "无权限"):
        super().__init__(code=403, msg=msg)
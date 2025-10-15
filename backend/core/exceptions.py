from fastapi import HTTPException, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException
from typing import Dict, Any
import traceback
import logging

logger = logging.getLogger(__name__)

class AppException(HTTPException):
    """自定义应用异常"""
    def __init__(self, status_code: int, detail: str, error_code: str = None):
        super().__init__(status_code=status_code, detail=detail)
        self.error_code = error_code

class DatabaseException(AppException):
    """数据库异常"""
    def __init__(self, detail: str):
        super().__init__(status_code=500, detail=detail, error_code="DATABASE_ERROR")

class AuthenticationException(AppException):
    """认证异常"""
    def __init__(self, detail: str):
        super().__init__(status_code=401, detail=detail, error_code="AUTH_ERROR")

class AuthorizationException(AppException):
    """授权异常"""
    def __init__(self, detail: str):
        super().__init__(status_code=403, detail=detail, error_code="AUTHORIZATION_ERROR")

class ValidationException(AppException):
    """验证异常"""
    def __init__(self, detail: str):
        super().__init__(status_code=422, detail=detail, error_code="VALIDATION_ERROR")

class NotFoundException(AppException):
    """资源未找到异常"""
    def __init__(self, detail: str):
        super().__init__(status_code=404, detail=detail, error_code="NOT_FOUND")

class BadRequestException(AppException):
    """请求错误异常"""
    def __init__(self, detail: str):
        super().__init__(status_code=400, detail=detail, error_code="BAD_REQUEST")

def create_error_response(
    status_code: int,
    message: str,
    error_code: str = None,
    details: Dict[str, Any] = None
) -> Dict[str, Any]:
    """创建标准错误响应格式"""
    response = {
        "error": True,
        "message": message,
        "status_code": status_code,
        "timestamp": None  # 将在处理器中添加时间戳
    }

    if error_code:
        response["error_code"] = error_code

    if details:
        response["details"] = details

    return response

async def http_exception_handler(request: Request, exc: HTTPException) -> JSONResponse:
    """HTTP异常处理器"""
    logger.error(f"HTTP Exception: {exc.status_code} - {exc.detail}")

    response_data = create_error_response(
        status_code=exc.status_code,
        message=exc.detail,
        error_code=getattr(exc, 'error_code', None)
    )

    return JSONResponse(
        status_code=exc.status_code,
        content=response_data
    )

async def validation_exception_handler(request: Request, exc: RequestValidationError) -> JSONResponse:
    """验证异常处理器"""
    logger.error(f"Validation Error: {exc.errors()}")

    response_data = create_error_response(
        status_code=422,
        message="请求数据验证失败",
        error_code="VALIDATION_ERROR",
        details={"errors": exc.errors()}
    )

    return JSONResponse(
        status_code=422,
        content=response_data
    )

async def general_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    """通用异常处理器"""
    logger.error(f"Unexpected Error: {str(exc)}")
    logger.error(traceback.format_exc())

    response_data = create_error_response(
        status_code=500,
        message="内部服务器错误",
        error_code="INTERNAL_ERROR"
    )

    return JSONResponse(
        status_code=500,
        content=response_data
    )

def setup_exception_handlers(app):
    """设置应用异常处理器"""
    app.add_exception_handler(HTTPException, http_exception_handler)
    app.add_exception_handler(StarletteHTTPException, http_exception_handler)
    app.add_exception_handler(RequestValidationError, validation_exception_handler)
    app.add_exception_handler(Exception, general_exception_handler)
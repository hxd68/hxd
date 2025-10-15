from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from starlette.middleware.base import BaseHTTPMiddleware
from fastapi import Request, Response
import time
import logging
from typing import Callable
from .config import config

logger = logging.getLogger(__name__)

class LoggingMiddleware(BaseHTTPMiddleware):
    """日志中间件"""

    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        start_time = time.time()

        # 记录请求信息
        logger.info(f"Request: {request.method} {request.url}")

        # 处理请求
        response = await call_next(request)

        # 计算处理时间
        process_time = time.time() - start_time

        # 记录响应信息
        logger.info(f"Response: {response.status_code} - {process_time:.4f}s")

        # 添加处理时间到响应头
        response.headers["X-Process-Time"] = str(process_time)

        return response

class SecurityHeadersMiddleware(BaseHTTPMiddleware):
    """安全头中间件"""

    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        response = await call_next(request)

        # 添加安全头
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["X-XSS-Protection"] = "1; mode=block"
        response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
        response.headers["Content-Security-Policy"] = "default-src 'self'"

        return response

def setup_cors(app):
    """设置CORS中间件"""
    app.add_middleware(
        CORSMiddleware,
        allow_origins=config.CORS.ALLOWED_ORIGINS,
        allow_credentials=config.CORS.ALLOW_CREDENTIALS,
        allow_methods=config.CORS.ALLOW_METHODS,
        allow_headers=config.CORS.ALLOW_HEADERS,
    )

def setup_trusted_hosts(app):
    """设置可信主机中间件"""
    app.add_middleware(
        TrustedHostMiddleware,
        allowed_hosts=["*"]  # 生产环境应该限制具体域名
    )

def setup_middleware(app):
    """设置所有中间件"""
    setup_cors(app)
    setup_trusted_hosts(app)

    # 添加自定义中间件
    app.add_middleware(LoggingMiddleware)
    app.add_middleware(SecurityHeadersMiddleware)
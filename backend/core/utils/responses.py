from fastapi import Response
from fastapi.responses import JSONResponse
from typing import Any, Dict, Optional, Union
import json
from datetime import datetime

class ResponseHelper:
    """响应工具类"""

    @staticmethod
    def success_response(
        data: Any = None,
        message: str = "操作成功",
        status_code: int = 200,
        **kwargs
    ) -> JSONResponse:
        """成功响应"""
        response_data = {
            "success": True,
            "message": message,
            "timestamp": datetime.now().isoformat(),
            "data": data
        }

        # 添加额外的字段
        response_data.update(kwargs)

        return JSONResponse(
            status_code=status_code,
            content=response_data
        )

    @staticmethod
    def error_response(
        message: str = "操作失败",
        status_code: int = 400,
        error_code: str = None,
        details: Dict = None,
        **kwargs
    ) -> JSONResponse:
        """错误响应"""
        response_data = {
            "success": False,
            "message": message,
            "timestamp": datetime.now().isoformat(),
            "error_code": error_code
        }

        if details:
            response_data["details"] = details

        # 添加额外的字段
        response_data.update(kwargs)

        return JSONResponse(
            status_code=status_code,
            content=response_data
        )

    @staticmethod
    def paginated_response(
        data: list,
        total: int,
        page: int,
        page_size: int,
        message: str = "查询成功"
    ) -> JSONResponse:
        """分页响应"""
        response_data = {
            "success": True,
            "message": message,
            "timestamp": datetime.now().isoformat(),
            "data": {
                "items": data,
                "pagination": {
                    "total": total,
                    "page": page,
                    "page_size": page_size,
                    "total_pages": (total + page_size - 1) // page_size,
                    "has_next": page * page_size < total,
                    "has_prev": page > 1
                }
            }
        }

        return JSONResponse(
            status_code=200,
            content=response_data
        )

    @staticmethod
    def file_response(
        file_path: str,
        filename: str,
        media_type: str = "application/octet-stream"
    ) -> Response:
        """文件响应"""
        from fastapi.responses import FileResponse
        return FileResponse(
            path=file_path,
            filename=filename,
            media_type=media_type
        )

class ApiResponse:
    """API响应封装"""

    @staticmethod
    def created(data: Any = None, message: str = "创建成功") -> JSONResponse:
        """创建成功响应"""
        return ResponseHelper.success_response(
            data=data,
            message=message,
            status_code=201
        )

    @staticmethod
    def updated(data: Any = None, message: str = "更新成功") -> JSONResponse:
        """更新成功响应"""
        return ResponseHelper.success_response(
            data=data,
            message=message,
            status_code=200
        )

    @staticmethod
    def deleted(message: str = "删除成功") -> JSONResponse:
        """删除成功响应"""
        return ResponseHelper.success_response(
            message=message,
            status_code=200
        )

    @staticmethod
    def not_found(message: str = "资源未找到") -> JSONResponse:
        """未找到响应"""
        return ResponseHelper.error_response(
            message=message,
            status_code=404,
            error_code="NOT_FOUND"
        )

    @staticmethod
    def bad_request(message: str = "请求错误", details: Dict = None) -> JSONResponse:
        """错误请求响应"""
        return ResponseHelper.error_response(
            message=message,
            status_code=400,
            error_code="BAD_REQUEST",
            details=details
        )

    @staticmethod
    def unauthorized(message: str = "未授权访问") -> JSONResponse:
        """未授权响应"""
        return ResponseHelper.error_response(
            message=message,
            status_code=401,
            error_code="UNAUTHORIZED"
        )

    @staticmethod
    def forbidden(message: str = "禁止访问") -> JSONResponse:
        """禁止访问响应"""
        return ResponseHelper.error_response(
            message=message,
            status_code=403,
            error_code="FORBIDDEN"
        )

    @staticmethod
    def server_error(message: str = "服务器内部错误") -> JSONResponse:
        """服务器错误响应"""
        return ResponseHelper.error_response(
            message=message,
            status_code=500,
            error_code="SERVER_ERROR"
        )

    @staticmethod
    def validation_error(message: str = "数据验证失败", details: Dict = None) -> JSONResponse:
        """验证错误响应"""
        return ResponseHelper.error_response(
            message=message,
            status_code=422,
            error_code="VALIDATION_ERROR",
            details=details
        )
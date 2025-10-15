"""
认证模块
"""
from .password import verify_password, get_password_hash
from .jwt import create_access_token, verify_token
from .dependencies import (
    authenticate_user,
    get_current_user,
    get_current_active_user,
    get_current_admin,
    get_current_teacher,
    get_current_student,
    require_roles,
    get_admin_or_teacher,
    get_teacher_or_student,
    security
)

# 向后兼容的配置变量
SECRET_KEY = "your-secret-key-change-in-production"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

__all__ = [
    "verify_password",
    "get_password_hash",
    "create_access_token",
    "verify_token",
    "authenticate_user",
    "get_current_user",
    "get_current_active_user",
    "get_current_admin",
    "get_current_teacher",
    "get_current_student",
    "require_roles",
    "get_admin_or_teacher",
    "get_teacher_or_student",
    "security",
    "SECRET_KEY",
    "ALGORITHM",
    "ACCESS_TOKEN_EXPIRE_MINUTES"
]
"""
认证依赖模块
"""
from typing import Optional, Union
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import User, Admin, Teacher, Student, UserRole
from ..schemas import TokenData
from .jwt import verify_token
from .password import verify_password
from ..exceptions import AuthenticationException, AuthorizationException

# Bearer认证
security = HTTPBearer()

def authenticate_user(db: Session, username: str, password: str) -> Optional[User]:
    """验证用户"""
    user = db.query(User).filter(User.username == username).first()
    if not user:
        return None
    if not verify_password(password, user.password):
        return None
    return user

def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
) -> User:
    """获取当前用户"""
    username = verify_token(credentials.credentials)
    if username is None:
        raise AuthenticationException("Could not validate credentials")

    user = db.query(User).filter(User.username == username).first()
    if user is None:
        raise AuthenticationException("User not found")
    if not user.is_active:
        raise AuthenticationException("Inactive user")

    return user

def get_current_active_user(current_user: User = Depends(get_current_user)) -> User:
    """获取当前活跃用户"""
    if not current_user.is_active:
        raise AuthenticationException("Inactive user")
    return current_user

# 角色依赖
def get_current_admin(current_user: User = Depends(get_current_active_user), db: Session = Depends(get_db)) -> Admin:
    """获取当前管理员用户"""
    if current_user.role != UserRole.ADMIN:
        raise AuthorizationException("Not enough permissions")

    admin = db.query(Admin).filter(Admin.id == current_user.id).first()
    if not admin:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Admin profile not found"
        )
    return admin

def get_current_teacher(current_user: User = Depends(get_current_active_user), db: Session = Depends(get_db)) -> Teacher:
    """获取当前教师用户"""
    if current_user.role != UserRole.TEACHER:
        raise AuthorizationException("Not enough permissions")

    teacher = db.query(Teacher).filter(Teacher.id == current_user.id).first()
    if not teacher:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Teacher profile not found"
        )
    return teacher

def get_current_student(current_user: User = Depends(get_current_active_user), db: Session = Depends(get_db)) -> Student:
    """获取当前学生用户"""
    if current_user.role != UserRole.STUDENT:
        raise AuthorizationException("Not enough permissions")

    student = db.query(Student).filter(Student.id == current_user.id).first()
    if not student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student profile not found"
        )
    return student

# 权限检查装饰器
def require_roles(allowed_roles: list[UserRole]):
    """检查用户角色的装饰器"""
    def role_checker(current_user: User = Depends(get_current_active_user)) -> User:
        if current_user.role not in allowed_roles:
            raise AuthorizationException("Not enough permissions")
        return current_user
    return role_checker

# 管理员或教师权限
def get_admin_or_teacher(current_user: User = Depends(get_current_active_user)) -> Union[Admin, Teacher]:
    """获取管理员或教师用户"""
    if current_user.role not in [UserRole.ADMIN, UserRole.TEACHER]:
        raise AuthorizationException("Not enough permissions")
    return current_user

# 教师或学生权限
def get_teacher_or_student(current_user: User = Depends(get_current_active_user)) -> Union[Teacher, Student]:
    """获取教师或学生用户"""
    if current_user.role not in [UserRole.TEACHER, UserRole.STUDENT]:
        raise AuthorizationException("Not enough permissions")
    return current_user
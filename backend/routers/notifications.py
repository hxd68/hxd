from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from core.database import get_db
from core.models import User, Notification, Student, Teacher, Class, UserRole, NotificationType
from core.schemas import NotificationResponse, NotificationCreate, NotificationUpdate
from core.auth import get_current_active_user, require_roles

router = APIRouter(prefix="/notifications", tags=["通知公告"])

@router.get("/", response_model=List[NotificationResponse])
async def get_notifications(
    page: int = Query(1, ge=1),
    size: int = Query(20, ge=1, le=100),
    notification_type: Optional[str] = Query(None),
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """获取通知列表"""
    query = db.query(Notification)

    # 根据用户角色过滤
    if current_user.role == UserRole.STUDENT:
        # 学生只能看到发给所有学生或自己班级的通知
        student_profile = db.query(Student).filter(Student.id == current_user.id).first()
        student_class_id = student_profile.class_id if student_profile else None
        query = query.filter(
            (Notification.target_role == UserRole.STUDENT) | (Notification.target_role.is_(None))
        )
        if student_class_id:
            query = query.filter(
                (Notification.target_class_id == student_class_id) | (Notification.target_class_id.is_(None))
            )
    elif current_user.role == UserRole.TEACHER:
        # 教师可以看到所有通知
        pass
    # 管理员可以看到所有通知

    # 按类型过滤
    if notification_type:
        query = query.filter(Notification.notification_type == notification_type)

    # 按重要性过滤
    query = query.order_by(Notification.is_important.desc(), Notification.published_at.desc())

    notifications = query.offset((page - 1) * size).limit(size).all()

    result = []
    for notification in notifications:
        result.append(NotificationResponse(
            id=notification.id,
            title=notification.title,
            content=notification.content,
            notification_type=notification.notification_type,
            target_role=notification.target_role,
            target_class_id=notification.target_class_id,
            is_important=notification.is_important,
            sender_id=notification.sender_id,
            published_at=notification.published_at,
            sender_name=db.query(User).filter(User.id == notification.sender_id).first().username if notification.sender_id else None
        ))

    return result

@router.get("/{notification_id}", response_model=NotificationResponse)
async def get_notification(
    notification_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """获取通知详情"""
    notification = db.query(Notification).filter(Notification.id == notification_id).first()
    if not notification:
        raise HTTPException(status_code=404, detail="通知不存在")

    return NotificationResponse(
        id=notification.id,
        title=notification.title,
        content=notification.content,
        notification_type=notification.notification_type,
        target_role=notification.target_role,
        target_class_id=notification.target_class_id,
        is_important=notification.is_important,
        sender_id=notification.sender_id,
        published_at=notification.published_at,
        sender_name=db.query(User).filter(User.id == notification.sender_id).first().username if notification.sender_id else None
    )

# 只有管理员和教师可以创建通知
@router.post("/", response_model=NotificationResponse)
async def create_notification(
    notification_data: NotificationCreate,
    current_user: User = Depends(require_roles([UserRole.ADMIN, UserRole.TEACHER])),
    db: Session = Depends(get_db)
):
    """创建通知"""
    # 验证权限
    if current_user.role == UserRole.TEACHER:
        # 教师只能发给自己的班级
        if notification_data.target_role and notification_data.target_role != UserRole.STUDENT:
            raise HTTPException(status_code=403, detail="教师只能向学生发布通知")

        if notification_data.target_class_id:
            # 验证班级是否属于该教师
            teacher_profile = db.query(Teacher).filter(Teacher.id == current_user.id).first()
            if teacher_profile:
                class_obj = db.query(Class).filter(
                    Class.id == notification_data.target_class_id,
                    Class.teacher_id == teacher_profile.id
                ).first()
                if not class_obj:
                    raise HTTPException(status_code=403, detail="无权向该班级发布通知")

    notification = Notification(
        title=notification_data.title,
        content=notification_data.content,
        sender_id=current_user.id,
        notification_type=notification_data.notification_type,
        target_role=notification_data.target_role,
        target_class_id=notification_data.target_class_id,
        is_important=notification_data.is_important
    )
    db.add(notification)
    db.commit()

    return NotificationResponse(
        id=notification.id,
        title=notification.title,
        content=notification.content,
        notification_type=notification.notification_type,
        target_role=notification.target_role,
        target_class_id=notification.target_class_id,
        is_important=notification.is_important,
        sender_id=notification.sender_id,
        published_at=notification.published_at,
        sender_name=current_user.username
    )

@router.put("/{notification_id}", response_model=NotificationResponse)
async def update_notification(
    notification_id: int,
    notification_update: NotificationUpdate,
    current_user: User = Depends(require_roles([UserRole.ADMIN])),
    db: Session = Depends(get_db)
):
    """更新通知（仅管理员）"""
    notification = db.query(Notification).filter(Notification.id == notification_id).first()
    if not notification:
        raise HTTPException(status_code=404, detail="通知不存在")

    # 只有通知的发布者或管理员可以修改
    if notification.sender_id != current_user.id and current_user.role != UserRole.ADMIN:
        raise HTTPException(status_code=403, detail="无权修改此通知")

    if notification_update.title is not None:
        notification.title = notification_update.title
    if notification_update.content is not None:
        notification.content = notification_update.content
    if notification_update.notification_type is not None:
        notification.notification_type = notification_update.notification_type
    if notification_update.target_role is not None:
        notification.target_role = notification_update.target_role
    if notification_update.target_class_id is not None:
        notification.target_class_id = notification_update.target_class_id
    if notification_update.is_important is not None:
        notification.is_important = notification_update.is_important

    db.commit()

    return NotificationResponse(
        id=notification.id,
        title=notification.title,
        content=notification.content,
        notification_type=notification.notification_type,
        target_role=notification.target_role,
        target_class_id=notification.target_class_id,
        is_important=notification.is_important,
        sender_id=notification.sender_id,
        published_at=notification.published_at,
        sender_name=db.query(User).filter(User.id == notification.sender_id).first().username if notification.sender_id else None
    )

@router.delete("/{notification_id}")
async def delete_notification(
    notification_id: int,
    current_user: User = Depends(require_roles([UserRole.ADMIN])),
    db: Session = Depends(get_db)
):
    """删除通知（仅管理员）"""
    notification = db.query(Notification).filter(Notification.id == notification_id).first()
    if not notification:
        raise HTTPException(status_code=404, detail="通知不存在")

    # 只有通知的发布者或管理员可以删除
    if notification.sender_id != current_user.id and current_user.role != UserRole.ADMIN:
        raise HTTPException(status_code=403, detail="无权删除此通知")

    db.delete(notification)
    db.commit()

    return {"message": "通知删除成功"}

# 获取通知类型列表
@router.get("/types/list")
async def get_notification_types():
    """获取通知类型列表"""
    return [
        {"value": "general", "label": "一般通知"},
        {"value": "exam", "label": "考试通知"},
        {"value": "assignment", "label": "作业通知"},
        {"value": "schedule", "label": "课程安排"},
        {"value": "scholarship", "label": "奖学金通知"}
    ]
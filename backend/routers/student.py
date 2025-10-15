from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import func
from core.database import get_db
from core.models import User, Student, Course, Grade, Homework, HomeworkSubmission, Notification, Class, UserRole
from core.schemas import (
    StudentResponse, CourseResponse, GradeResponse, HomeworkResponse,
    HomeworkSubmissionResponse, NotificationResponse, StudentStatisticsResponse
)
from core.auth import get_current_student, get_current_user

router = APIRouter(prefix="/student", tags=["学生"])

@router.get("/profile", response_model=StudentResponse)
async def get_profile(
    current_student: Student = Depends(get_current_student),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """获取学生个人信息"""
    class_name = None
    if current_student.class_info:
        class_name = current_student.class_info.class_name

    return StudentResponse(
        id=current_student.id,
        username=current_user.username,
        email=current_user.email,
        phone=current_user.phone,
        student_id=current_student.student_id,
        real_name=current_student.real_name,
        class_id=current_student.class_id,
        grade=current_student.grade,
        enrollment_date=current_student.enrollment_date,
        class_name=class_name
    )

@router.get("/statistics", response_model=StudentStatisticsResponse)
async def get_statistics(
    current_student: Student = Depends(get_current_student),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """获取学生统计信息"""
    # 计算平均成绩
    avg_score_result = db.query(func.avg(Grade.score)).filter(
        Grade.student_id == current_student.id
    ).first()
    average_score = float(avg_score_result[0] or 0)

    # 计算GPA（简化版本）
    def calculate_gpa(score):
        if score >= 90: return 4.0
        if score >= 85: return 3.7
        if score >= 82: return 3.3
        if score >= 78: return 3.0
        if score >= 75: return 2.7
        if score >= 72: return 2.3
        if score >= 68: return 2.0
        if score >= 64: return 1.5
        if score >= 60: return 1.0
        return 0.0

    # 获取所有成绩并计算GPA
    grades = db.query(Grade).filter(Grade.student_id == current_student.id).all()
    total_points = 0
    total_credits = 0

    for grade in grades:
        if grade.course:
            gpa_points = calculate_gpa(grade.score) * grade.course.credits
            total_points += gpa_points
            total_credits += grade.course.credits

    gpa = round(total_points / total_credits, 2) if total_credits > 0 else 0.0

    # 统计待交作业
    pending_homework = db.query(HomeworkSubmission).join(Homework).join(Course).filter(
        HomeworkSubmission.student_id == current_student.id,
        Course.class_id == current_student.class_id,
        HomeworkSubmission.status == "pending"
    ).count()

    # 按类型统计成绩
    grades_by_type = {}
    for grade in grades:
        grade_type = grade.grade_type.value
        if grade_type not in grades_by_type:
            grades_by_type[grade_type] = []
        grades_by_type[grade_type].append(grade.score)

    # 最近通知
    recent_notifications = db.query(Notification).filter(
        (Notification.target_role == UserRole.STUDENT) | (Notification.target_role.is_(None)),
        (Notification.target_class_id == current_student.class_id) | (Notification.target_class_id.is_(None))
    ).order_by(Notification.published_at.desc()).limit(5).all()

    notification_responses = []
    for notification in recent_notifications:
        notification_responses.append(NotificationResponse(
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

    return StudentStatisticsResponse(
        average_score=round(average_score, 1),
        gpa=gpa,
        total_credits=total_credits,
        pending_homework=pending_homework,
        grades_by_type={k: {"scores": v, "avg": round(sum(v)/len(v), 1)} for k, v in grades_by_type.items()},
        recent_notifications=notification_responses
    )

# 成绩查询
@router.get("/grades", response_model=List[GradeResponse])
async def get_grades(
    current_student: Student = Depends(get_current_student),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """获取学生成绩"""
    grades = db.query(Grade).filter(Grade.student_id == current_student.id).all()

    result = []
    for grade in grades:
        result.append(GradeResponse(
            id=grade.id,
            student_id=grade.student_id,
            course_id=grade.course_id,
            teacher_id=grade.teacher_id,
            score=grade.score,
            max_score=grade.max_score,
            grade_type=grade.grade_type,
            exam_date=grade.exam_date,
            remarks=grade.remarks,
            created_at=grade.created_at,
            student_name=current_student.real_name,
            course_name=grade.course.course_name if grade.course else None,
            teacher_name=db.query(User).filter(User.id == grade.teacher_id).first().username if grade.teacher else None
        ))

    return result

# 课程查询
@router.get("/courses", response_model=List[CourseResponse])
async def get_courses(
    current_student: Student = Depends(get_current_student),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """获取学生课程"""
    courses = db.query(Course).filter(Course.class_id == current_student.class_id).all()

    result = []
    for course in courses:
        result.append(CourseResponse(
            id=course.id,
            course_code=course.course_code,
            course_name=course.course_name,
            credits=course.credits,
            description=course.description,
            teacher_id=course.teacher_id,
            class_id=course.class_id,
            semester=course.semester,
            created_at=course.created_at,
            teacher_name=db.query(User).filter(User.id == course.teacher_id).first().username if course.teacher else None,
            class_name=current_student.class_info.class_name if current_student.class_info else None
        ))

    return result

# 作业管理
@router.get("/homework", response_model=List[HomeworkResponse])
async def get_homework(
    status: Optional[str] = Query(None),  # pending, submitted, graded
    current_student: Student = Depends(get_current_student),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """获取学生作业"""
    query = db.query(Homework).join(Course).filter(
        Course.class_id == current_student.class_id
    )

    homework_list = query.all()

    result = []
    for hw in homework_list:
        # 检查提交状态
        submission = db.query(HomeworkSubmission).filter(
            HomeworkSubmission.homework_id == hw.id,
            HomeworkSubmission.student_id == current_student.id
        ).first()

        # 如果指定了状态过滤
        if status:
            submission_status = submission.status if submission else "pending"
            if submission_status != status:
                continue

        result.append(HomeworkResponse(
            id=hw.id,
            title=hw.title,
            description=hw.description,
            course_id=hw.course_id,
            teacher_id=hw.teacher_id,
            due_date=hw.due_date,
            max_score=hw.max_score,
            created_at=hw.created_at,
            course_name=hw.course.course_name if hw.course else None,
            teacher_name=db.query(User).filter(User.id == hw.teacher_id).first().username if hw.teacher else None
        ))

    return result

@router.get("/homework-submissions", response_model=List[HomeworkSubmissionResponse])
async def get_homework_submissions(
    current_student: Student = Depends(get_current_student),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """获取学生作业提交记录"""
    submissions = db.query(HomeworkSubmission).filter(
        HomeworkSubmission.student_id == current_student.id
    ).all()

    result = []
    for submission in submissions:
        result.append(HomeworkSubmissionResponse(
            id=submission.id,
            homework_id=submission.homework_id,
            student_id=submission.student_id,
            content=submission.content,
            attachment_path=submission.attachment_path,
            submitted_at=submission.submitted_at,
            score=submission.score,
            status=submission.status,
            feedback=submission.feedback,
            student_name=current_student.real_name,
            homework_title=submission.homework.title if submission.homework else None
        ))

    return result

@router.post("/homework-submissions", response_model=HomeworkSubmissionResponse)
async def submit_homework(
    homework_id: int,
    content: str,
    current_student: Student = Depends(get_current_student),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """提交作业"""
    # 检查作业是否存在且属于学生班级
    homework = db.query(Homework).join(Course).filter(
        Homework.id == homework_id,
        Course.class_id == current_student.class_id
    ).first()

    if not homework:
        raise HTTPException(status_code=404, detail="作业不存在")

    # 检查是否已提交
    existing_submission = db.query(HomeworkSubmission).filter(
        HomeworkSubmission.homework_id == homework_id,
        HomeworkSubmission.student_id == current_student.id
    ).first()

    if existing_submission:
        raise HTTPException(status_code=400, detail="作业已提交，如需修改请联系教师")

    # 创建提交记录
    submission = HomeworkSubmission(
        homework_id=homework_id,
        student_id=current_student.id,
        content=content,
        status="submitted"
    )
    db.add(submission)
    db.commit()

    return HomeworkSubmissionResponse(
        id=submission.id,
        homework_id=submission.homework_id,
        student_id=submission.student_id,
        content=submission.content,
        attachment_path=submission.attachment_path,
        submitted_at=submission.submitted_at,
        score=submission.score,
        status=submission.status,
        feedback=submission.feedback,
        student_name=current_student.real_name,
        homework_title=homework.title
    )

# 通知公告
@router.get("/notifications", response_model=List[NotificationResponse])
async def get_notifications(
    limit: int = Query(10, ge=1, le=50),
    current_student: Student = Depends(get_current_student),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """获取学生通知"""
    notifications = db.query(Notification).filter(
        (Notification.target_role == UserRole.STUDENT) | (Notification.target_role.is_(None)),
        (Notification.target_class_id == current_student.class_id) | (Notification.target_class_id.is_(None))
    ).order_by(Notification.published_at.desc()).limit(limit).all()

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

# 课程表
@router.get("/schedule")
async def get_schedule(
    current_student: Student = Depends(get_current_student),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """获取学生课程表"""
    courses = db.query(Course).filter(
        Course.class_id == current_student.class_id
    ).all()

    # 简化的课程表格式
    schedule = {
        "monday": [],
        "tuesday": [],
        "wednesday": [],
        "thursday": [],
        "friday": []
    }

    # 这里应该有具体的课程时间安排
    # 为了简化，我们只返回课程名称
    for course in courses:
        # 假设每门课每周两次，分布在不同天
        days = ["monday", "wednesday"]
        for day in days:
            schedule[day].append({
                "course_name": course.course_name,
                "teacher": db.query(User).filter(User.id == course.teacher_id).first().username if course.teacher else "未分配",
                "classroom": f"教3-{course.id:03d}",  # 模拟教室
                "time": "08:00-09:40"  # 模拟时间
            })

    return schedule
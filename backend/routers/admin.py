from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from core.database import get_db
from core.models import User, Admin, Teacher, Student, Class, Course, Grade, Notification, UserRole
from core.schemas import (
    AdminResponse, TeacherResponse, StudentResponse, ClassResponse, CourseResponse,
    StatisticsResponse, TeacherCreate, StudentCreate, ClassCreate, StudentUpdate
)
from core.auth import get_current_admin, get_password_hash

router = APIRouter(prefix="/admin", tags=["管理员"])

# 用户管理
@router.get("/statistics", response_model=StatisticsResponse)
async def get_statistics(
    current_admin: Admin = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    """获取系统统计信息"""
    total_students = db.query(Student).count()
    total_teachers = db.query(Teacher).count()
    total_classes = db.query(Class).count()
    total_courses = db.query(Course).count()
    active_students = db.query(Student).join(User).filter(User.is_active == True).count()

    # 最近30天的成绩数量
    from datetime import datetime, timedelta
    thirty_days_ago = datetime.utcnow() - timedelta(days=30)
    recent_grades = db.query(Grade).filter(Grade.created_at >= thirty_days_ago).count()

    return StatisticsResponse(
        total_students=total_students,
        total_teachers=total_teachers,
        total_classes=total_classes,
        total_courses=total_courses,
        active_students=active_students,
        recent_grades=recent_grades
    )

# 学生管理
@router.get("/students", response_model=List[StudentResponse])
async def get_students(
    page: int = Query(1, ge=1),
    size: int = Query(20, ge=1, le=100),
    search: Optional[str] = Query(None),
    class_id: Optional[int] = Query(None),
    current_admin: Admin = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    """获取学生列表"""
    query = db.query(Student).join(User).filter(User.is_active == True)

    if search:
        query = query.filter(
            Student.real_name.contains(search) |
            Student.student_id.contains(search) |
            User.username.contains(search)
        )

    if class_id:
        query = query.filter(Student.class_id == class_id)

    students = query.offset((page - 1) * size).limit(size).all()

    result = []
    for student in students:
        class_name = None
        if student.class_info:
            class_name = student.class_info.class_name

        result.append(StudentResponse(
            id=student.id,
            username=student.username,
            email=student.email,
            phone=student.phone,
            student_id=student.student_id,
            real_name=student.real_name,
            class_id=student.class_id,
            grade=student.grade,
            enrollment_date=student.enrollment_date,
            class_name=class_name
        ))

    return result

@router.post("/students", response_model=StudentResponse)
async def create_student(
    student_data: StudentCreate,
    current_admin: Admin = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    """创建学生"""
    # 检查用户名是否已存在
    if db.query(User).filter(User.username == student_data.username).first():
        raise HTTPException(status_code=400, detail="用户名已存在")

    # 检查学号是否已存在
    if db.query(Student).filter(Student.student_id == student_data.student_id).first():
        raise HTTPException(status_code=400, detail="学号已存在")

    # 检查邮箱是否已存在
    if student_data.email and db.query(User).filter(User.email == student_data.email).first():
        raise HTTPException(status_code=400, detail="邮箱已存在")

    # 创建用户
    user = User(
        username=student_data.username,
        password=get_password_hash(student_data.password),
        email=student_data.email,
        phone=student_data.phone,
        role="student",
        is_active=True
    )
    db.add(user)
    db.flush()

    # 创建学生
    student = Student(
        id=user.id,
        student_id=student_data.student_id,
        real_name=student_data.real_name,
        class_id=student_data.class_id,
        grade=student_data.grade
    )
    db.add(student)
    db.commit()

    class_name = None
    if student.class_info:
        class_name = student.class_info.class_name

    return StudentResponse(
        id=student.id,
        username=student.username,
        email=student.email,
        phone=student.phone,
        student_id=student.student_id,
        real_name=student.real_name,
        class_id=student.class_id,
        grade=student.grade,
        enrollment_date=student.enrollment_date,
        class_name=class_name
    )

@router.put("/students/{student_id}", response_model=StudentResponse)
async def update_student(
    student_id: int,
    student_update: StudentUpdate,
    current_admin: Admin = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    """更新学生信息"""
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="学生不存在")

    # 更新用户信息
    user = db.query(User).filter(User.id == student_id).first()
    if student_update.email is not None:
        if db.query(User).filter(User.email == student_update.email, User.id != student_id).first():
            raise HTTPException(status_code=400, detail="邮箱已存在")
        user.email = student_update.email

    if student_update.phone is not None:
        user.phone = student_update.phone

    # 更新学生信息
    if student_update.real_name is not None:
        student.real_name = student_update.real_name
    if student_update.class_id is not None:
        student.class_id = student_update.class_id
    if student_update.grade is not None:
        student.grade = student_update.grade

    db.commit()

    class_name = None
    if student.class_info:
        class_name = student.class_info.class_name

    return StudentResponse(
        id=student.id,
        username=student.username,
        email=student.email,
        phone=student.phone,
        student_id=student.student_id,
        real_name=student.real_name,
        class_id=student.class_id,
        grade=student.grade,
        enrollment_date=student.enrollment_date,
        class_name=class_name
    )

@router.delete("/students/{student_id}")
async def delete_student(
    student_id: int,
    current_admin: Admin = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    """删除学生"""
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="学生不存在")

    # 软删除：设置为不活跃
    user = db.query(User).filter(User.id == student_id).first()
    user.is_active = False
    db.commit()

    return {"message": "学生删除成功"}

# 教师管理
@router.get("/teachers", response_model=List[TeacherResponse])
async def get_teachers(
    page: int = Query(1, ge=1),
    size: int = Query(20, ge=1, le=100),
    search: Optional[str] = Query(None),
    current_admin: Admin = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    """获取教师列表"""
    query = db.query(Teacher).join(User).filter(User.is_active == True)

    if search:
        query = query.filter(
            Teacher.teacher_id.contains(search) |
            User.username.contains(search) |
            Teacher.title.contains(search)
        )

    teachers = query.offset((page - 1) * size).limit(size).all()

    result = []
    for teacher in teachers:
        result.append(TeacherResponse(
            id=teacher.id,
            username=teacher.username,
            email=teacher.email,
            phone=teacher.phone,
            teacher_id=teacher.teacher_id,
            title=teacher.title,
            department=teacher.department,
            created_at=teacher.created_at
        ))

    return result

@router.post("/teachers", response_model=TeacherResponse)
async def create_teacher(
    teacher_data: TeacherCreate,
    current_admin: Admin = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    """创建教师"""
    # 检查用户名是否已存在
    if db.query(User).filter(User.username == teacher_data.username).first():
        raise HTTPException(status_code=400, detail="用户名已存在")

    # 检查工号是否已存在
    if db.query(Teacher).filter(Teacher.teacher_id == teacher_data.teacher_id).first():
        raise HTTPException(status_code=400, detail="工号已存在")

    # 检查邮箱是否已存在
    if teacher_data.email and db.query(User).filter(User.email == teacher_data.email).first():
        raise HTTPException(status_code=400, detail="邮箱已存在")

    # 创建用户
    user = User(
        username=teacher_data.username,
        password=get_password_hash(teacher_data.password),
        email=teacher_data.email,
        phone=teacher_data.phone,
        role="teacher",
        is_active=True
    )
    db.add(user)
    db.flush()

    # 创建教师
    teacher = Teacher(
        id=user.id,
        teacher_id=teacher_data.teacher_id,
        title=teacher_data.title,
        department=teacher_data.department
    )
    db.add(teacher)
    db.commit()

    return TeacherResponse(
        id=teacher.id,
        username=teacher.username,
        email=teacher.email,
        phone=teacher.phone,
        teacher_id=teacher.teacher_id,
        title=teacher.title,
        department=teacher.department,
        created_at=teacher.created_at
    )

# 班级管理
@router.get("/classes", response_model=List[ClassResponse])
async def get_classes(
    current_admin: Admin = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    """获取班级列表"""
    classes = db.query(Class).all()

    result = []
    for cls in classes:
        # 统计学生数量
        student_count = db.query(Student).filter(
            Student.class_id == cls.id
        ).join(User).filter(User.is_active == True).count()

        # 获取教师姓名
        teacher_name = None
        if cls.teacher_id:
            teacher = db.query(Teacher).filter(Teacher.id == cls.teacher_id).first()
            if teacher:
                teacher_name = teacher.username

        result.append(ClassResponse(
            id=cls.id,
            class_name=cls.class_name,
            grade_level=cls.grade_level,
            department=cls.department,
            teacher_id=cls.teacher_id,
            max_students=cls.max_students,
            created_at=cls.created_at,
            student_count=student_count,
            teacher_name=teacher_name
        ))

    return result

@router.post("/classes", response_model=ClassResponse)
async def create_class(
    class_data: ClassCreate,
    current_admin: Admin = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    """创建班级"""
    cls = Class(**class_data.dict())
    db.add(cls)
    db.commit()

    return ClassResponse(
        id=cls.id,
        class_name=cls.class_name,
        grade_level=cls.grade_level,
        department=cls.department,
        teacher_id=cls.teacher_id,
        max_students=cls.max_students,
        created_at=cls.created_at,
        student_count=0,
        teacher_name=None
    )
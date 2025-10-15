from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from core.database import get_db
from core.models import User, Teacher, Student, Class, Course, Grade, Homework, HomeworkSubmission, Notification, UserRole
from core.schemas import (
    TeacherResponse, StudentResponse, CourseResponse, GradeResponse,
    HomeworkResponse, HomeworkSubmissionResponse, TeacherStatisticsResponse,
    GradeCreate, HomeworkCreate, HomeworkSubmissionUpdate
)
from core.auth import get_current_teacher, get_current_user

router = APIRouter(prefix="/teacher", tags=["教师"])

@router.get("/statistics", response_model=TeacherStatisticsResponse)
async def get_statistics(
    current_teacher: Teacher = Depends(get_current_teacher),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """获取教师统计信息"""
    # 获取教师管理的班级
    my_classes = db.query(Class).filter(Class.teacher_id == current_teacher.id).all()
    my_class_ids = [cls.id for cls in my_classes]

    # 统计学生数量
    my_students = db.query(Student).filter(
        Student.class_id.in_(my_class_ids)
    ).count()

    # 统计课程数量
    my_courses = db.query(Course).filter(Course.teacher_id == current_teacher.id).count()

    # 最近30天的成绩数量
    from datetime import datetime, timedelta
    thirty_days_ago = datetime.utcnow() - timedelta(days=30)
    recent_grades = db.query(Grade).filter(
        Grade.teacher_id == current_teacher.id,
        Grade.created_at >= thirty_days_ago
    ).count()

    # 待批改的作业提交数量
    pending_submissions = db.query(HomeworkSubmission).join(Homework).filter(
        Homework.teacher_id == current_teacher.id,
        HomeworkSubmission.status == "submitted"
    ).count()

    return TeacherStatisticsResponse(
        my_students=my_students,
        my_classes=len(my_classes),
        my_courses=my_courses,
        recent_grades=recent_grades,
        pending_homework_submissions=pending_submissions
    )

# 学生管理
@router.get("/students", response_model=List[StudentResponse])
async def get_my_students(
    page: int = Query(1, ge=1),
    size: int = Query(20, ge=1, le=100),
    search: Optional[str] = Query(None),
    class_id: Optional[int] = Query(None),
    current_teacher: Teacher = Depends(get_current_teacher),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """获取教师管理的班级学生"""
    # 获取教师管理的班级
    my_classes = db.query(Class).filter(Class.teacher_id == current_teacher.id).all()
    my_class_ids = [cls.id for cls in my_classes]

    query = db.query(Student).filter(
        Student.class_id.in_(my_class_ids)
    )

    if class_id:
        if class_id not in my_class_ids:
            raise HTTPException(status_code=403, detail="无权访问该班级")
        query = query.filter(Student.class_id == class_id)

    if search:
        query = query.filter(
            Student.real_name.contains(search) |
            Student.student_id.contains(search)
        )

    students = query.offset((page - 1) * size).limit(size).all()

    result = []
    for student in students:
        # 获取学生用户信息
        user = db.query(User).filter(User.id == student.id).first()

        class_name = None
        if student.class_info:
            class_name = student.class_info.class_name

        result.append(StudentResponse(
            id=student.id,
            username=user.username if user else None,
            email=user.email if user else None,
            phone=user.phone if user else None,
            student_id=student.student_id,
            real_name=student.real_name,
            class_id=student.class_id,
            grade=student.grade,
            enrollment_date=student.enrollment_date,
            class_name=class_name
        ))

    return result

@router.get("/classes", response_model=List[dict])
async def get_my_classes(
    current_teacher: Teacher = Depends(get_current_teacher),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """获取教师管理的班级"""
    classes = db.query(Class).filter(Class.teacher_id == current_teacher.id).all()

    result = []
    for cls in classes:
        # 统计学生数量
        student_count = db.query(Student).filter(
            Student.class_id == cls.id
        ).count()

        result.append({
            "id": cls.id,
            "class_name": cls.class_name,
            "grade_level": cls.grade_level,
            "department": cls.department,
            "student_count": student_count,
            "max_students": cls.max_students
        })

    return result

# 课程管理
@router.get("/courses", response_model=List[CourseResponse])
async def get_my_courses(
    current_teacher: Teacher = Depends(get_current_teacher),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """获取教师教授的课程"""
    courses = db.query(Course).filter(Course.teacher_id == current_teacher.id).all()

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
            teacher_name=current_user.username,
            class_name=course.class_info.class_name if course.class_info else None
        ))

    return result

# 成绩管理
@router.get("/grades", response_model=List[GradeResponse])
async def get_grades(
    course_id: Optional[int] = Query(None),
    student_id: Optional[int] = Query(None),
    current_teacher: Teacher = Depends(get_current_teacher),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """获取教师录入的成绩"""
    query = db.query(Grade).filter(Grade.teacher_id == current_teacher.id)

    if course_id:
        # 检查是否是教师自己的课程
        course = db.query(Course).filter(
            Course.id == course_id,
            Course.teacher_id == current_teacher.id
        ).first()
        if not course:
            raise HTTPException(status_code=403, detail="无权访问该课程")
        query = query.filter(Grade.course_id == course_id)

    if student_id:
        # 检查是否是教师管理的学生
        student = db.query(Student).join(Class).filter(
            Student.id == student_id,
            Class.teacher_id == current_teacher.id
        ).first()
        if not student:
            raise HTTPException(status_code=403, detail="无权访问该学生")
        query = query.filter(Grade.student_id == student_id)

    grades = query.all()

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
            student_name=grade.student.real_name if grade.student else None,
            course_name=grade.course.course_name if grade.course else None,
            teacher_name=current_user.username
        ))

    return result

@router.post("/grades", response_model=GradeResponse)
async def create_grade(
    grade_data: GradeCreate,
    current_teacher: Teacher = Depends(get_current_teacher),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """录入成绩"""
    # 检查课程是否属于当前教师
    course = db.query(Course).filter(
        Course.id == grade_data.course_id,
        Course.teacher_id == current_teacher.id
    ).first()
    if not course:
        raise HTTPException(status_code=403, detail="无权操作该课程")

    # 检查学生是否是教师管理的学生
    student = db.query(Student).join(Class).filter(
        Student.id == grade_data.student_id,
        Class.teacher_id == current_teacher.id
    ).first()
    if not student:
        raise HTTPException(status_code=403, detail="无权操作该学生")

    # 检查是否已有相同类型的成绩
    existing_grade = db.query(Grade).filter(
        Grade.student_id == grade_data.student_id,
        Grade.course_id == grade_data.course_id,
        Grade.grade_type == grade_data.grade_type
    ).first()
    if existing_grade:
        raise HTTPException(status_code=400, detail="该学生已有此类型成绩")

    grade = Grade(
        student_id=grade_data.student_id,
        course_id=grade_data.course_id,
        teacher_id=current_teacher.id,
        score=grade_data.score,
        max_score=grade_data.max_score,
        grade_type=grade_data.grade_type,
        exam_date=grade_data.exam_date,
        remarks=grade_data.remarks
    )
    db.add(grade)
    db.commit()

    return GradeResponse(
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
        student_name=student.real_name,
        course_name=course.course_name,
        teacher_name=current_user.username
    )

# 作业管理
@router.get("/homework", response_model=List[HomeworkResponse])
async def get_homework(
    course_id: Optional[int] = Query(None),
    current_teacher: Teacher = Depends(get_current_teacher),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """获取教师发布的作业"""
    query = db.query(Homework).filter(Homework.teacher_id == current_teacher.id)

    if course_id:
        query = query.filter(Homework.course_id == course_id)

    homework_list = query.all()

    result = []
    for hw in homework_list:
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
            teacher_name=current_user.username
        ))

    return result

@router.post("/homework", response_model=HomeworkResponse)
async def create_homework(
    homework_data: HomeworkCreate,
    current_teacher: Teacher = Depends(get_current_teacher),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """发布作业"""
    # 检查课程是否属于当前教师
    course = db.query(Course).filter(
        Course.id == homework_data.course_id,
        Course.teacher_id == current_teacher.id
    ).first()
    if not course:
        raise HTTPException(status_code=403, detail="无权操作该课程")

    homework = Homework(
        title=homework_data.title,
        description=homework_data.description,
        course_id=homework_data.course_id,
        teacher_id=current_teacher.id,
        due_date=homework_data.due_date,
        max_score=homework_data.max_score
    )
    db.add(homework)
    db.commit()

    return HomeworkResponse(
        id=homework.id,
        title=homework.title,
        description=homework.description,
        course_id=homework.course_id,
        teacher_id=homework.teacher_id,
        due_date=homework.due_date,
        max_score=homework.max_score,
        created_at=homework.created_at,
        course_name=course.course_name,
        teacher_name=current_user.username
    )

# 作业提交管理
@router.get("/homework-submissions", response_model=List[HomeworkSubmissionResponse])
async def get_homework_submissions(
    homework_id: Optional[int] = Query(None),
    current_teacher: Teacher = Depends(get_current_teacher),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """获取作业提交"""
    query = db.query(HomeworkSubmission).join(Homework).filter(
        Homework.teacher_id == current_teacher.id
    )

    if homework_id:
        query = query.filter(HomeworkSubmission.homework_id == homework_id)

    submissions = query.all()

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
            student_name=submission.student.real_name if submission.student else None,
            homework_title=submission.homework.title if submission.homework else None
        ))

    return result

@router.put("/homework-submissions/{submission_id}", response_model=HomeworkSubmissionResponse)
async def grade_homework_submission(
    submission_id: int,
    submission_update: HomeworkSubmissionUpdate,
    current_teacher: Teacher = Depends(get_current_teacher),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """批改作业"""
    submission = db.query(HomeworkSubmission).join(Homework).filter(
        HomeworkSubmission.id == submission_id,
        Homework.teacher_id == current_teacher.id
    ).first()

    if not submission:
        raise HTTPException(status_code=404, detail="作业提交不存在")

    if submission_update.score is not None:
        submission.score = submission_update.score
    if submission_update.feedback is not None:
        submission.feedback = submission_update.feedback
    if submission_update.status is not None:
        submission.status = submission_update.status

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
        student_name=submission.student.real_name if submission.student else None,
        homework_title=submission.homework.title if submission.homework else None
    )
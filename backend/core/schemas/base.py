from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime
from enum import Enum

# 枚举类型
class UserRole(str, Enum):
    ADMIN = "admin"
    TEACHER = "teacher"
    STUDENT = "student"

class GradeType(str, Enum):
    HOMEWORK = "homework"
    QUIZ = "quiz"
    MIDTERM = "midterm"
    FINAL = "final"

class NotificationType(str, Enum):
    GENERAL = "general"
    EXAM = "exam"
    ASSIGNMENT = "assignment"
    SCHEDULE = "schedule"
    SCHOLARSHIP = "scholarship"

class HomeworkStatus(str, Enum):
    PENDING = "pending"
    SUBMITTED = "submitted"
    GRADED = "graded"

# 用户相关
class UserBase(BaseModel):
    username: str
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    is_active: bool = True

class UserCreate(UserBase):
    password: str
    role: UserRole

class UserUpdate(BaseModel):
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    is_active: Optional[bool] = None

class UserResponse(UserBase):
    id: int
    role: UserRole
    created_at: datetime

    class Config:
        from_attributes = True

class UserLogin(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str
    user: UserResponse

class TokenData(BaseModel):
    username: Optional[str] = None

# 管理员相关
class AdminBase(BaseModel):
    employee_id: str
    department: Optional[str] = None

class AdminCreate(AdminBase):
    username: str
    password: str
    email: Optional[EmailStr] = None
    phone: Optional[str] = None

class AdminUpdate(BaseModel):
    department: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None

class AdminResponse(AdminBase):
    id: int
    username: str
    email: Optional[str]
    phone: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True

# 教师相关
class TeacherBase(BaseModel):
    teacher_id: str
    title: Optional[str] = None
    department: Optional[str] = None

class TeacherCreate(TeacherBase):
    username: str
    password: str
    email: Optional[EmailStr] = None
    phone: Optional[str] = None

class TeacherUpdate(BaseModel):
    title: Optional[str] = None
    department: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None

class TeacherResponse(TeacherBase):
    id: int
    username: str
    email: Optional[str]
    phone: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True

# 学生相关
class StudentBase(BaseModel):
    student_id: str
    real_name: str
    class_id: Optional[int] = None
    grade: Optional[str] = None

class StudentCreate(StudentBase):
    username: str
    password: str
    email: Optional[EmailStr] = None
    phone: Optional[str] = None

class StudentUpdate(BaseModel):
    real_name: Optional[str] = None
    class_id: Optional[int] = None
    grade: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None

class StudentResponse(StudentBase):
    id: int
    username: str
    email: Optional[str]
    phone: Optional[str]
    enrollment_date: datetime
    class_name: Optional[str] = None  # 来自关联的班级

    class Config:
        from_attributes = True

# 班级相关
class ClassBase(BaseModel):
    class_name: str
    grade_level: Optional[str] = None
    department: Optional[str] = None
    teacher_id: Optional[int] = None
    max_students: int = 50

class ClassCreate(ClassBase):
    pass

class ClassUpdate(BaseModel):
    class_name: Optional[str] = None
    grade_level: Optional[str] = None
    department: Optional[str] = None
    teacher_id: Optional[int] = None
    max_students: Optional[int] = None

class ClassResponse(ClassBase):
    id: int
    created_at: datetime
    student_count: Optional[int] = 0
    teacher_name: Optional[str] = None

    class Config:
        from_attributes = True

# 课程相关
class CourseBase(BaseModel):
    course_code: str
    course_name: str
    credits: int = 3
    description: Optional[str] = None
    teacher_id: int
    class_id: int
    semester: str

class CourseCreate(CourseBase):
    pass

class CourseUpdate(BaseModel):
    course_name: Optional[str] = None
    credits: Optional[int] = None
    description: Optional[str] = None
    teacher_id: Optional[int] = None
    class_id: Optional[int] = None
    semester: Optional[str] = None

class CourseResponse(CourseBase):
    id: int
    created_at: datetime
    teacher_name: Optional[str] = None
    class_name: Optional[str] = None

    class Config:
        from_attributes = True

# 成绩相关
class GradeBase(BaseModel):
    student_id: int
    course_id: int
    score: float
    max_score: float = 100
    grade_type: GradeType
    remarks: Optional[str] = None

class GradeCreate(GradeBase):
    exam_date: Optional[datetime] = None

class GradeUpdate(BaseModel):
    score: Optional[float] = None
    remarks: Optional[str] = None

class GradeResponse(GradeBase):
    id: int
    teacher_id: int
    exam_date: datetime
    created_at: datetime
    student_name: Optional[str] = None
    course_name: Optional[str] = None
    teacher_name: Optional[str] = None

    class Config:
        from_attributes = True

# 作业相关
class HomeworkBase(BaseModel):
    title: str
    description: Optional[str] = None
    course_id: int
    due_date: datetime
    max_score: float = 100

class HomeworkCreate(HomeworkBase):
    pass

class HomeworkUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    due_date: Optional[datetime] = None
    max_score: Optional[float] = None

class HomeworkResponse(HomeworkBase):
    id: int
    teacher_id: int
    created_at: datetime
    course_name: Optional[str] = None
    teacher_name: Optional[str] = None

    class Config:
        from_attributes = True

# 作业提交相关
class HomeworkSubmissionBase(BaseModel):
    homework_id: int
    content: Optional[str] = None
    attachment_path: Optional[str] = None

class HomeworkSubmissionCreate(HomeworkSubmissionBase):
    pass

class HomeworkSubmissionUpdate(BaseModel):
    score: Optional[float] = None
    feedback: Optional[str] = None
    status: Optional[HomeworkStatus] = None

class HomeworkSubmissionResponse(HomeworkSubmissionBase):
    id: int
    student_id: int
    submitted_at: datetime
    score: Optional[float] = None
    status: HomeworkStatus
    feedback: Optional[str] = None
    student_name: Optional[str] = None
    homework_title: Optional[str] = None

    class Config:
        from_attributes = True

# 通知相关
class NotificationBase(BaseModel):
    title: str
    content: str
    notification_type: NotificationType
    target_role: Optional[UserRole] = None
    target_class_id: Optional[int] = None
    is_important: bool = False

class NotificationCreate(NotificationBase):
    pass

class NotificationUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    notification_type: Optional[NotificationType] = None
    target_role: Optional[UserRole] = None
    target_class_id: Optional[int] = None
    is_important: Optional[bool] = None

class NotificationResponse(NotificationBase):
    id: int
    sender_id: int
    published_at: datetime
    sender_name: Optional[str] = None

    class Config:
        from_attributes = True

# 统计相关
class StatisticsResponse(BaseModel):
    total_students: int
    total_teachers: int
    total_classes: int
    total_courses: int
    active_students: int
    recent_grades: int

class StudentStatisticsResponse(BaseModel):
    average_score: float
    gpa: float
    total_credits: int
    pending_homework: int
    grades_by_type: dict
    recent_notifications: List[NotificationResponse]

class TeacherStatisticsResponse(BaseModel):
    my_students: int
    my_classes: int
    my_courses: int
    recent_grades: int
    pending_homework_submissions: int

# 分页相关
class PaginationParams(BaseModel):
    page: int = 1
    size: int = 20

class PaginatedResponse(BaseModel):
    items: List[dict]
    total: int
    page: int
    size: int
    pages: int
from sqlalchemy import Column, Integer, String, DateTime, Boolean, Text, ForeignKey, Float, Enum
from sqlalchemy.orm import relationship
from datetime import datetime
import enum

# 从数据库模块导入Base
from ..database import Base

# 用户角色枚举
class UserRole(enum.Enum):
    ADMIN = "admin"
    TEACHER = "teacher"
    STUDENT = "student"

# 成绩类型枚举
class GradeType(enum.Enum):
    HOMEWORK = "homework"
    QUIZ = "quiz"
    MIDTERM = "midterm"
    FINAL = "final"

# 通知类型枚举
class NotificationType(enum.Enum):
    GENERAL = "general"
    EXAM = "exam"
    ASSIGNMENT = "assignment"
    SCHEDULE = "schedule"
    SCHOLARSHIP = "scholarship"

# 作业状态枚举
class HomeworkStatus(enum.Enum):
    PENDING = "pending"
    SUBMITTED = "submitted"
    GRADED = "graded"

# 用户表（统一用户表）
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    password = Column(String(255), nullable=False)  # 存储哈希密码
    email = Column(String(100), unique=True, index=True)
    phone = Column(String(20))
    role = Column(Enum(UserRole), nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # 一对一关系
    admin_profile = relationship("Admin", back_populates="user", uselist=False)
    teacher_profile = relationship("Teacher", back_populates="user", uselist=False)
    student_profile = relationship("Student", back_populates="user", uselist=False)

# 管理员表
class Admin(Base):
    __tablename__ = "admins"

    id = Column(Integer, ForeignKey('users.id'), primary_key=True)
    employee_id = Column(String(20), unique=True, nullable=False)
    department = Column(String(100))

    # 关系
    user = relationship("User", back_populates="admin_profile")

# 教师表
class Teacher(Base):
    __tablename__ = "teachers"

    id = Column(Integer, ForeignKey('users.id'), primary_key=True)
    teacher_id = Column(String(20), unique=True, nullable=False)
    title = Column(String(50))  # 职称
    department = Column(String(100))

    # 关系
    user = relationship("User", back_populates="teacher_profile")
    courses_taught = relationship("Course", back_populates="teacher")
    grades_given = relationship("Grade", back_populates="teacher")
    homework_created = relationship("Homework", back_populates="teacher")

# 学生表
class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, ForeignKey('users.id'), primary_key=True)
    student_id = Column(String(20), unique=True, nullable=False)
    real_name = Column(String(50), nullable=False)
    class_id = Column(Integer, ForeignKey('classes.id'))
    grade = Column(String(20))  # 年级
    enrollment_date = Column(DateTime, default=datetime.utcnow)

    # 关系
    user = relationship("User", back_populates="student_profile")
    class_info = relationship("Class", back_populates="students")
    grades_received = relationship("Grade", back_populates="student")
    homework_submissions = relationship("HomeworkSubmission", back_populates="student")

# 班级表
class Class(Base):
    __tablename__ = "classes"

    id = Column(Integer, primary_key=True, index=True)
    class_name = Column(String(50), nullable=False)
    grade_level = Column(String(20))  # 年级
    department = Column(String(100))
    teacher_id = Column(Integer, ForeignKey('teachers.id'))
    max_students = Column(Integer, default=50)
    created_at = Column(DateTime, default=datetime.utcnow)

    # 关系
    students = relationship("Student", back_populates="class_info")
    courses = relationship("Course", back_populates="class_info")
    teacher = relationship("Teacher")

# 课程表
class Course(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True, index=True)
    course_code = Column(String(20), unique=True, nullable=False)
    course_name = Column(String(100), nullable=False)
    credits = Column(Integer, default=3)
    description = Column(Text)
    teacher_id = Column(Integer, ForeignKey('teachers.id'))
    class_id = Column(Integer, ForeignKey('classes.id'))
    semester = Column(String(50))  # 学期
    created_at = Column(DateTime, default=datetime.utcnow)

    # 关系
    teacher = relationship("Teacher", back_populates="courses_taught")
    class_info = relationship("Class", back_populates="courses")
    grades = relationship("Grade", back_populates="course")
    homework = relationship("Homework", back_populates="course")

# 成绩表
class Grade(Base):
    __tablename__ = "grades"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey('students.id'), nullable=False)
    course_id = Column(Integer, ForeignKey('courses.id'), nullable=False)
    teacher_id = Column(Integer, ForeignKey('teachers.id'), nullable=False)
    score = Column(Float, nullable=False)
    max_score = Column(Float, default=100)
    grade_type = Column(Enum(GradeType), nullable=False)
    exam_date = Column(DateTime, default=datetime.utcnow)
    remarks = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)

    # 关系
    student = relationship("Student", back_populates="grades_received")
    course = relationship("Course", back_populates="grades")
    teacher = relationship("Teacher", back_populates="grades_given")

# 作业表
class Homework(Base):
    __tablename__ = "homework"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    description = Column(Text)
    course_id = Column(Integer, ForeignKey('courses.id'), nullable=False)
    teacher_id = Column(Integer, ForeignKey('teachers.id'), nullable=False)
    due_date = Column(DateTime, nullable=False)
    max_score = Column(Float, default=100)
    created_at = Column(DateTime, default=datetime.utcnow)

    # 关系
    course = relationship("Course", back_populates="homework")
    teacher = relationship("Teacher", back_populates="homework_created")
    submissions = relationship("HomeworkSubmission", back_populates="homework")

# 作业提交表
class HomeworkSubmission(Base):
    __tablename__ = "homework_submissions"

    id = Column(Integer, primary_key=True, index=True)
    homework_id = Column(Integer, ForeignKey('homework.id'), nullable=False)
    student_id = Column(Integer, ForeignKey('students.id'), nullable=False)
    content = Column(Text)
    attachment_path = Column(String(500))  # 附件路径
    submitted_at = Column(DateTime, default=datetime.utcnow)
    score = Column(Float)
    status = Column(Enum(HomeworkStatus), default=HomeworkStatus.PENDING)
    feedback = Column(Text)

    # 关系
    homework = relationship("Homework", back_populates="submissions")
    student = relationship("Student", back_populates="homework_submissions")

# 通知公告表
class Notification(Base):
    __tablename__ = "notifications"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    content = Column(Text, nullable=False)
    sender_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    notification_type = Column(Enum(NotificationType), nullable=False)
    target_role = Column(Enum(UserRole))  # 目标角色，为空则表示所有角色
    target_class_id = Column(Integer, ForeignKey('classes.id'))  # 目标班级，为空则表示所有班级
    is_important = Column(Boolean, default=False)
    published_at = Column(DateTime, default=datetime.utcnow)

    # 关系
    sender = relationship("User", foreign_keys=[sender_id])

# 选课记录表
class CourseSelection(Base):
    __tablename__ = "course_selections"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey('students.id'), nullable=False)
    course_id = Column(Integer, ForeignKey('courses.id'), nullable=False)
    semester = Column(String(50), nullable=False)
    selected_at = Column(DateTime, default=datetime.utcnow)

    # 关系
    student = relationship("Student")
    course = relationship("Course")

# 系统日志表
class SystemLog(Base):
    __tablename__ = "system_logs"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey('users.id'))
    action = Column(String(100), nullable=False)  # 操作类型
    resource = Column(String(100))  # 操作资源
    details = Column(Text)  # 详细信息
    ip_address = Column(String(45))
    user_agent = Column(String(500))
    created_at = Column(DateTime, default=datetime.utcnow)

    # 关系
    user = relationship("User")
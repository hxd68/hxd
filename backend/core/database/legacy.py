"""
遗留数据库功能模块
将原有的database.py功能迁移到core模块中
"""
import logging
from .connection import db_connection, Base
from ..utils.helpers import StringHelper
from ..models import User, Admin, Teacher, Student, Class, Course, UserRole
from ..auth.password import get_password_hash

logger = logging.getLogger(__name__)

# 向后兼容的函数和变量
engine = db_connection.engine
SessionLocal = db_connection.SessionLocal

def get_db():
    """获取数据库会话（向后兼容）"""
    return db_connection.get_db()

def create_tables():
    """创建所有数据库表（向后兼容）"""
    return db_connection.create_tables()

def init_database():
    """初始化数据库，创建默认数据"""
    db = SessionLocal()

    try:
        # 检查是否已有管理员
        admin_exists = db.query(Admin).first()

        if not admin_exists:
            logger.info("创建默认管理员数据...")

            # 创建默认管理员
            admin_user = User(
                username="admin",
                password=get_password_hash("admin123"),
                email="admin@example.com",
                role=UserRole.ADMIN,
                is_active=True
            )
            db.add(admin_user)
            db.flush()

            admin = Admin(
                id=admin_user.id,
                employee_id="A001",
                department="系统管理部"
            )
            db.add(admin)

            # 创建示例班级
            class1 = Class(
                class_name="计算机1班",
                grade_level="大三",
                department="计算机系",
                max_students=50
            )
            class2 = Class(
                class_name="计算机2班",
                grade_level="大三",
                department="计算机系",
                max_students=50
            )
            db.add(class1)
            db.add(class2)
            db.flush()

            # 创建示例教师
            teacher_user = User(
                username="teacher",
                password=get_password_hash("teacher123"),
                email="teacher@example.com",
                role=UserRole.TEACHER,
                is_active=True
            )
            db.add(teacher_user)
            db.flush()

            teacher = Teacher(
                id=teacher_user.id,
                teacher_id="T001",
                title="副教授",
                department="计算机系"
            )
            db.add(teacher)

            # 将教师分配到班级
            class1.teacher_id = teacher.id
            db.flush()

            # 创建示例学生
            student_user = User(
                username="student",
                password=get_password_hash("student123"),
                email="student@example.com",
                role=UserRole.STUDENT,
                is_active=True
            )
            db.add(student_user)
            db.flush()

            student = Student(
                id=student_user.id,
                student_id="2021001",
                real_name="张三",
                class_id=class1.id,
                grade="大三"
            )
            db.add(student)

            # 创建更多示例学生
            for i in range(2, 6):
                student_user = User(
                    username=f"student{i}",
                    password=get_password_hash(f"student{i}123"),
                    email=f"student{i}@example.com",
                    role=UserRole.STUDENT,
                    is_active=True
                )
                db.add(student_user)
                db.flush()

                student = Student(
                    id=student_user.id,
                    student_id=f"202100{i}",
                    real_name=f"学生{i}",
                    class_id=class1.id if i <= 3 else class2.id,
                    grade="大三"
                )
                db.add(student)

            # 创建示例课程
            course1 = Course(
                course_code="CS301",
                course_name="数据结构",
                credits=4,
                description="数据结构与算法",
                teacher_id=teacher.id,
                class_id=class1.id,
                semester="2023-2024第一学期"
            )
            course2 = Course(
                course_code="CS302",
                course_name="算法设计",
                credits=3,
                description="高级算法设计",
                teacher_id=teacher.id,
                class_id=class1.id,
                semester="2023-2024第一学期"
            )
            course3 = Course(
                course_code="CS303",
                course_name="数据库原理",
                credits=3,
                description="数据库系统原理",
                teacher_id=teacher.id,
                class_id=class2.id,
                semester="2023-2024第一学期"
            )
            db.add(course1)
            db.add(course2)
            db.add(course3)

            db.commit()
            logger.info("默认数据创建完成")
            logger.info("   管理员账号: admin / admin123")
            logger.info("   教师账号: teacher / teacher123")
            logger.info("   学生账号: student / student123")
            logger.info("   更多学生: student2-student5 / student{i}123")
        else:
            logger.info("数据库已初始化")

    except Exception as e:
        logger.error(f"数据库初始化失败: {e}")
        db.rollback()
        raise
    finally:
        db.close()

# 导出原有的全局变量用于向后兼容
__all__ = [
    "engine",
    "SessionLocal",
    "Base",
    "get_db",
    "create_tables",
    "init_database"
]
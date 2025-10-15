
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy.pool import QueuePool
import pymysql
import logging
from ..config import config

logger = logging.getLogger(__name__)

# 安装MySQL驱动
pymysql.install_as_MySQLdb()

class DatabaseConnection:
    """数据库连接管理"""

    def __init__(self):
        self.engine = None
        self.SessionLocal = None
        self.Base = declarative_base()

    def create_engine(self):
        """创建数据库引擎"""
        try:
            self.engine = create_engine(
                config.DATABASE.DATABASE_URL,
                poolclass=QueuePool,
                pool_size=config.DATABASE.POOL_SIZE,
                max_overflow=config.DATABASE.MAX_OVERFLOW,
                pool_timeout=config.DATABASE.POOL_TIMEOUT,
                pool_recycle=config.DATABASE.POOL_RECYCLE,
                echo=config.APP.DEBUG
            )

            # 测试连接
            with self.engine.connect() as connection:
                logger.info("数据库连接成功")

            return self.engine
        except Exception as e:
            logger.error(f"数据库连接失败: {e}")
            raise

    def create_session_factory(self):
        """创建会话工厂"""
        if not self.engine:
            self.create_engine()

        self.SessionLocal = sessionmaker(
            autocommit=False,
            autoflush=False,
            bind=self.engine
        )
        return self.SessionLocal

    def get_db(self):
        """获取数据库会话"""
        if not self.SessionLocal:
            self.create_session_factory()

        db = self.SessionLocal()
        try:
            yield db
        finally:
            db.close()

    def create_tables(self):
        """创建所有表"""
        if not self.engine:
            self.create_engine()

        try:
            self.Base.metadata.create_all(bind=self.engine)
            logger.info("数据库表创建完成")
        except Exception as e:
            logger.error(f"数据库表创建失败: {e}")
            raise

# 全局数据库连接实例
db_connection = DatabaseConnection()

# 初始化数据库连接
try:
    db_connection.create_engine()
    db_connection.create_session_factory()
except Exception as e:
    logger.error(f"数据库初始化失败: {e}")
    # 不在这里抛出异常，让应用继续启动，在运行时再处理连接问题

# 导出常用函数和变量
get_db = db_connection.get_db
create_tables = db_connection.create_tables
Base = db_connection.Base
SessionLocal = db_connection.SessionLocal
engine = db_connection.engine
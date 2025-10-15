from sqlalchemy.orm import Session
from contextlib import contextmanager
from typing import Generator
import logging
from .connection import db_connection

logger = logging.getLogger(__name__)

class DatabaseSession:
    """数据库会话管理"""

    @staticmethod
    @contextmanager
    def get_session() -> Generator[Session, None, None]:
        """获取数据库会话的上下文管理器"""
        session = db_connection.SessionLocal()
        try:
            yield session
            session.commit()
        except Exception as e:
            session.rollback()
            logger.error(f"数据库会话错误: {e}")
            raise
        finally:
            session.close()

    @staticmethod
    def get_db_session() -> Session:
        """获取数据库会话（用于FastAPI依赖注入）"""
        return next(db_connection.get_db())

    @staticmethod
    def execute_with_transaction(session: Session, operation: callable, *args, **kwargs):
        """在事务中执行操作"""
        try:
            result = operation(session, *args, **kwargs)
            session.commit()
            return result
        except Exception as e:
            session.rollback()
            logger.error(f"事务执行失败: {e}")
            raise

    @staticmethod
    def bulk_insert(session: Session, model_class, data_list: list):
        """批量插入数据"""
        try:
            objects = [model_class(**data) for data in data_list]
            session.bulk_save_objects(objects)
            session.commit()
            return objects
        except Exception as e:
            session.rollback()
            logger.error(f"批量插入失败: {e}")
            raise

    @staticmethod
    def bulk_update(session: Session, model_class, data_list: list, id_field: str = "id"):
        """批量更新数据"""
        try:
            for data in data_list:
                session.query(model_class).filter(
                    getattr(model_class, id_field) == data[id_field]
                ).update(data)
            session.commit()
        except Exception as e:
            session.rollback()
            logger.error(f"批量更新失败: {e}")
            raise
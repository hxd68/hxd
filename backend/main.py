from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
import uvicorn
import logging
import os

# 导入模块
from core.config import config
from core.database import create_tables
from core.middleware import setup_middleware
from core.exceptions import setup_exception_handlers
from core.utils.responses import ResponseHelper

# 导入路由
from routers import auth, admin, teacher, student, notifications
from core.database.legacy import init_database

# 配置日志
logging.basicConfig(
    level=getattr(logging, config.LOG.LOG_LEVEL),
    format=config.LOG.LOG_FORMAT
)

logger = logging.getLogger(__name__)

# 创建FastAPI应用
app = FastAPI(
    title=config.APP.APP_NAME,
    description="基于FastAPI的学生信息管理系统后端API",
    version=config.APP.VERSION,
    debug=config.APP.DEBUG,
    docs_url="/docs",
    redoc_url="/redoc"
)

# 设置中间件
# setup_middleware(app)

# 设置异常处理
setup_exception_handlers(app)

# 注册路由
app.include_router(auth.router, prefix="/api")
app.include_router(admin.router, prefix="/api")
app.include_router(teacher.router, prefix="/api")
app.include_router(student.router, prefix="/api")
app.include_router(notifications.router, prefix="/api")

# 根路径
@app.get("/")
async def root():
    """根路径"""
    return ResponseHelper.success_response(
        data={
            "name": config.APP.APP_NAME,
            "version": config.APP.VERSION,
        },
        message="欢迎使用学生信息管理系统 API"
    )

# 健康检查
@app.get("/health")
async def health_check():
    """健康检查"""
    try:
        # 测试数据库连接
        from core.database import engine
        with engine.connect() as connection:
            from sqlalchemy import text
            connection.execute(text("SELECT 1"))

        return ResponseHelper.success_response(
            data={
                "status": "healthy",
                "database": "connected",
                "version": config.VERSION
            },
            message="系统运行正常"
        )
    except Exception as e:
        logger.error(f"健康检查失败: {e}")
        return ResponseHelper.error_response(
            message="系统异常",
            status_code=500,
            error_code="HEALTH_CHECK_FAILED"
        )

# 应用启动事件
@app.on_event("startup")
async def startup_event():
    """应用启动时执行"""
    logger.info("🚀 正在启动学生信息管理系统...")

    # 确保数据库连接
    from core.database import db_connection
    try:
        db_connection.create_engine()
        logger.info("✅ 数据库连接成功")
    except Exception as e:
        logger.error(f"❌ 数据库连接失败: {e}")
        raise

    # 创建数据库表
    try:
        create_tables()
        logger.info("✅ 数据库表创建完成")
    except Exception as e:
        logger.error(f"❌ 数据库表创建失败: {e}")
        raise

    # 初始化数据库
    try:
        init_database()
        logger.info("✅ 数据库初始化完成")
    except Exception as e:
        logger.error(f"❌ 数据库初始化失败: {e}")
        raise

    logger.info("🎉 系统启动完成！")
    logger.info(f"📚 API文档: http://localhost:{config.SERVER.PORT}/docs")
    logger.info(f"🔍 ReDoc文档: http://localhost:{config.SERVER.PORT}/redoc")

# 应用关闭事件
@app.on_event("shutdown")
async def shutdown_event():
    """应用关闭时执行"""
    logger.info("👋 正在关闭学生信息管理系统...")

# 开发环境启动
if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host=config.SERVER.HOST,
        port=config.SERVER.PORT,
        reload=config.SERVER.RELOAD,
        log_level=config.SERVER.LOG_LEVEL
    )
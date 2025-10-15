#!/usr/bin/env python3
"""
应用启动脚本
"""

import sys
import os
import uvicorn

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def main():
    print("Starting Student Information Management System backend service...")

    # 检查环境变量
    if not os.getenv("DATABASE_URL"):
        print("Warning: DATABASE_URL environment variable not set")
        print("Please copy .env.example to .env and configure database connection")
        print("Or set environment variable DATABASE_URL=mysql://username:password@host:port/database")

    # 启动应用
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )

if __name__ == "__main__":
    main()
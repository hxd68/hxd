#!/usr/bin/env python3
"""
数据库初始化脚本
运行此脚本来创建数据库表和初始化数据
"""

import sys
import os

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from database import create_tables, init_database

def main():
    print("🗄️  开始初始化数据库...")

    try:
        # 创建数据库表
        print("📋 创建数据库表...")
        create_tables()
        print("✅ 数据库表创建完成")

        # 初始化数据
        print("📝 初始化数据...")
        init_database()
        print("✅ 数据初始化完成")

        print("\n🎉 数据库初始化成功！")
        print("\n默认账号信息：")
        print("  管理员: admin / admin123")
        print("  教师:   teacher / teacher123")
        print("  学生:   student / student123")

    except Exception as e:
        print(f"❌ 数据库初始化失败: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
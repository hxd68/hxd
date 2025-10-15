# 学生信息管理系统后端API

基于FastAPI构建的学生信息管理系统后端服务，支持管理员、教师、学生三种角色的完整功能。

## 🚀 功能特性

### 🔐 用户认证
- JWT令牌认证
- 角色权限控制
- 密码加密存储

### 👨‍💼 管理员功能
- 学生管理（增删改查）
- 教师管理（增删改查）
- 班级管理
- 系统统计
- 用户权限控制

### 👨‍🏫 教师功能
- 管理本班学生
- 成绩录入管理
- 作业发布批改
- 通知公告发布
- 教学统计

### 👨‍🎓 学生功能
- 个人信息查看
- 成绩查询统计
- 作业管理
- 课程表查看
- 通知公告查看

## 📋 数据库表结构

- `users` - 用户基础信息表
- `admins` - 管理员信息表
- `teachers` - 教师信息表
- `students` - 学生信息表
- `classes` - 班级信息表
- `courses` - 课程信息表
- `grades` - 成绩信息表
- `homework` - 作业信息表
- `homework_submissions` - 作业提交表
- `notifications` - 通知公告表
- `course_selections` - 选课记录表
- `system_logs` - 系统日志表

## 🛠️ 安装和配置

### 1. 环境要求
- Python 3.8+
- MySQL 5.7+

### 2. 安装依赖
```bash
pip install -r requirements.txt
```

### 3. 配置数据库
复制环境变量配置文件：
```bash
cp .env.example .env
```

编辑 `.env` 文件，配置数据库连接：
```env
DATABASE_URL=mysql://username:password@localhost:3306/student_management_system
SECRET_KEY=your-secret-key-change-in-production
```

### 4. 创建数据库
在MySQL中创建数据库：
```sql
CREATE DATABASE student_management_system CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### 5. 初始化数据库
```bash
python init_db.py
```

### 6. 启动服务
```bash
python start.py
```

或直接使用uvicorn：
```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

## 📚 API文档

启动服务后，可以通过以下地址访问API文档：

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 🔑 默认账号

系统初始化后会创建以下默认账号：

| 角色 | 用户名 | 密码 | 说明 |
|------|--------|------|------|
| 管理员 | admin | admin123 | 系统管理员 |
| 教师 | teacher | teacher123 | 示例教师 |
| 学生 | student | student123 | 示例学生 |

## 📡 主要API端点

### 认证相关
- `POST /api/auth/login` - 用户登录
- `GET /api/auth/me` - 获取当前用户信息
- `POST /api/auth/logout` - 用户登出

### 管理员API
- `GET /api/admin/statistics` - 获取系统统计
- `GET /api/admin/students` - 获取学生列表
- `POST /api/admin/students` - 创建学生
- `PUT /api/admin/students/{id}` - 更新学生
- `DELETE /api/admin/students/{id}` - 删除学生
- `GET /api/admin/teachers` - 获取教师列表
- `POST /api/admin/teachers` - 创建教师
- `GET /api/admin/classes` - 获取班级列表

### 教师API
- `GET /api/teacher/statistics` - 获取教师统计
- `GET /api/teacher/students` - 获取本班学生
- `GET /api/teacher/courses` - 获取教授课程
- `POST /api/teacher/grades` - 录入成绩
- `GET /api/teacher/homework` - 获取作业列表
- `POST /api/teacher/homework` - 发布作业
- `GET /api/teacher/homework-submissions` - 获取作业提交

### 学生API
- `GET /api/student/profile` - 获取个人信息
- `GET /api/student/statistics` - 获取学习统计
- `GET /api/student/grades` - 获取成绩列表
- `GET /api/student/courses` - 获取课程列表
- `GET /api/student/homework` - 获取作业列表
- `POST /api/student/homework-submissions` - 提交作业
- `GET /api/student/schedule` - 获取课程表

### 通知API
- `GET /api/notifications` - 获取通知列表
- `POST /api/notifications` - 发布通知
- `PUT /api/notifications/{id}` - 更新通知
- `DELETE /api/notifications/{id}` - 删除通知

## 🔒 权限控制

系统实现了基于角色的权限控制：

- **管理员**：拥有所有权限，可以管理所有用户和数据
- **教师**：只能管理自己班级的学生和课程
- **学生**：只能查看和管理自己的数据

## 🛡️ 安全特性

- JWT令牌认证
- 密码bcrypt加密
- CORS跨域保护
- SQL注入防护
- 请求参数验证
- 错误处理和日志记录

## 📝 开发说明

### 项目结构
```
backend/
├── main.py                 # 主应用文件
├── models.py              # 数据库模型
├── schemas.py             # Pydantic模式
├── auth.py                # 认证和权限
├── database.py            # 数据库配置
├── routers/               # API路由
│   ├── auth.py           # 认证路由
│   ├── admin.py          # 管理员API
│   ├── teacher.py        # 教师API
│   ├── student.py        # 学生API
│   └── notifications.py  # 通知API
├── init_db.py            # 数据库初始化脚本
├── start.py              # 启动脚本
├── requirements.txt      # 依赖包
├── .env.example         # 环境变量示例
└── README.md            # 说明文档
```

### 扩展开发
1. 在 `models.py` 中添加新的数据模型
2. 在 `schemas.py` 中定义对应的Pydantic模式
3. 在 `routers/` 中创建新的API路由
4. 在 `main.py` 中注册新路由
5. 运行 `python init_db.py` 更新数据库结构

## 🤝 贡献指南

1. Fork 项目
2. 创建特性分支
3. 提交更改
4. 推送到分支
5. 创建 Pull Request

## 📄 许可证

MIT License

## 🆘 问题反馈

如有问题，请提交 Issue 或联系开发团队。
import re
import hashlib
import json
import random
import string
from datetime import datetime, timedelta
from typing import Any, Dict, List, Optional, Union
import logging

logger = logging.getLogger(__name__)

class ValidationHelper:
    """验证工具类"""

    @staticmethod
    def is_valid_email(email: str) -> bool:
        """验证邮箱格式"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None

    @staticmethod
    def is_valid_phone(phone: str) -> bool:
        """验证手机号格式"""
        pattern = r'^1[3-9]\d{9}$'
        return re.match(pattern, phone) is not None

    @staticmethod
    def is_valid_username(username: str) -> bool:
        """验证用户名格式"""
        pattern = r'^[a-zA-Z0-9_]{3,20}$'
        return re.match(pattern, username) is not None

    @staticmethod
    def is_valid_password(password: str) -> bool:
        """验证密码强度"""
        if len(password) < 8:
            return False
        # 至少包含字母和数字
        has_letter = re.search(r'[a-zA-Z]', password) is not None
        has_number = re.search(r'\d', password) is not None
        return has_letter and has_number

class StringHelper:
    """字符串工具类"""

    @staticmethod
    def generate_random_string(length: int = 8) -> str:
        """生成随机字符串"""
        chars = string.ascii_letters + string.digits
        return ''.join(random.choice(chars) for _ in range(length))

    @staticmethod
    def generate_student_id(prefix: str = "2024") -> str:
        """生成学号"""
        random_num = ''.join(random.choices(string.digits, k=4))
        return f"{prefix}{random_num}"

    @staticmethod
    def generate_teacher_id(prefix: str = "T") -> str:
        """生成教师ID"""
        random_num = ''.join(random.choices(string.digits, k=4))
        return f"{prefix}{random_num}"

    @staticmethod
    def truncate_string(text: str, max_length: int = 100) -> str:
        """截断字符串"""
        if len(text) <= max_length:
            return text
        return text[:max_length-3] + "..."

    @staticmethod
    def snake_to_camel(snake_str: str) -> str:
        """蛇形转驼峰"""
        components = snake_str.split('_')
        return components[0] + ''.join(x.title() for x in components[1:])

    @staticmethod
    def camel_to_snake(camel_str: str) -> str:
        """驼峰转蛇形"""
        return re.sub('([a-z0-9])([A-Z])', r'\1_\2', camel_str).lower()

class DateTimeHelper:
    """日期时间工具类"""

    @staticmethod
    def format_datetime(dt: datetime, format_str: str = "%Y-%m-%d %H:%M:%S") -> str:
        """格式化日期时间"""
        return dt.strftime(format_str)

    @staticmethod
    def parse_datetime(date_str: str, format_str: str = "%Y-%m-%d %H:%M:%S") -> datetime:
        """解析日期时间字符串"""
        return datetime.strptime(date_str, format_str)

    @staticmethod
    def get_current_semester() -> str:
        """获取当前学期"""
        now = datetime.now()
        year = now.year
        month = now.month

        if month >= 9 or month <= 1:
            return f"{year}-{year+1}第一学期"
        elif 2 <= month <= 6:
            return f"{year-1}-{year}第二学期"
        else:
            return f"{year}-{year+1}暑期学期"

    @staticmethod
    def get_date_range(start_date: datetime, end_date: datetime) -> List[datetime]:
        """获取日期范围"""
        date_list = []
        current_date = start_date

        while current_date <= end_date:
            date_list.append(current_date)
            current_date += timedelta(days=1)

        return date_list

class FileHelper:
    """文件工具类"""

    @staticmethod
    def get_file_extension(filename: str) -> str:
        """获取文件扩展名"""
        return filename.split('.')[-1].lower() if '.' in filename else ''

    @staticmethod
    def is_allowed_file(filename: str, allowed_extensions: List[str]) -> bool:
        """检查文件类型是否允许"""
        extension = FileHelper.get_file_extension(filename)
        return extension in allowed_extensions

    @staticmethod
    def format_file_size(size_bytes: int) -> str:
        """格式化文件大小"""
        if size_bytes == 0:
            return "0B"

        size_names = ["B", "KB", "MB", "GB", "TB"]
        i = 0
        while size_bytes >= 1024 and i < len(size_names) - 1:
            size_bytes /= 1024.0
            i += 1

        return f"{size_bytes:.2f}{size_names[i]}"

class SecurityHelper:
    """安全工具类"""

    @staticmethod
    def hash_password(password: str, salt: str = None) -> str:
        """密码哈希"""
        if salt is None:
            salt = StringHelper.generate_random_string(16)

        salted_password = password + salt
        hashed = hashlib.sha256(salted_password.encode()).hexdigest()
        return f"{salt}${hashed}"

    @staticmethod
    def verify_password(password: str, hashed_password: str) -> bool:
        """验证密码"""
        try:
            salt, hash_value = hashed_password.split('$')
            salted_password = password + salt
            return hashlib.sha256(salted_password.encode()).hexdigest() == hash_value
        except:
            return False

    @staticmethod
    def sanitize_input(input_str: str) -> str:
        """清理输入字符串"""
        # 移除潜在的危险字符
        sanitized = re.sub(r'[<>"\']', '', input_str)
        return sanitized.strip()

class JsonHelper:
    """JSON工具类"""

    @staticmethod
    def to_json(obj: Any, indent: int = 2) -> str:
        """对象转JSON字符串"""
        return json.dumps(obj, ensure_ascii=False, indent=indent, default=str)

    @staticmethod
    def from_json(json_str: str) -> Dict:
        """JSON字符串转字典"""
        try:
            return json.loads(json_str)
        except json.JSONDecodeError:
            return {}

    @staticmethod
    def safe_get(data: Dict, keys: str, default: Any = None) -> Any:
        """安全获取嵌套字典值"""
        try:
            for key in keys.split('.'):
                data = data[key]
            return data
        except (KeyError, TypeError):
            return default
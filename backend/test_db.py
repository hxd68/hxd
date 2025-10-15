
#!/usr/bin/env python3
"""
Database initialization script for testing
"""
import pymysql
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Database connection info
DATABASE_URL = os.getenv("DATABASE_URL")
if DATABASE_URL and DATABASE_URL.startswith("mysql://"):
    DATABASE_URL = DATABASE_URL.replace("mysql://", "mysql+pymysql://", 1)

# Parse database connection info
def parse_db_url(url):
    """Parse database URL to get connection parameters"""
    if DATABASE_URL and DATABASE_URL.startswith("mysql+pymysql://"):
        # Remove mysql+pymysql:// prefix
        url = url.replace("mysql+pymysql://", "", 1)
    elif url.startswith("mysql://"):
        url = url.replace("mysql://", "", 1)

    # Parse URL: username:password@host:port/database
    if "@" in url:
        auth_part, host_part = url.split("@", 1)
        username, password = auth_part.split(":", 1) if ":" in auth_part else (auth_part, "")

        if "/" in host_part:
            host_port, database = host_part.split("/", 1)
        else:
            host_port, database = host_part, ""

        if ":" in host_port:
            host, port = host_port.split(":", 1)
        else:
            host, port = host_port, "3306"

        return {
            "host": host,
            "port": int(port),
            "username": username,
            "password": password,
            "database": database
        }

    return {}

# Parse connection parameters
db_params = parse_db_url(DATABASE_URL)
print(f"Database parameters: {db_params}")

# First connect without specifying database to create the database
try:
    connection = pymysql.connect(
        host=db_params["host"],
        port=db_params["port"],
        user=db_params["username"],
        password=db_params["password"],
        charset='utf8mb4'
    )
    print("Connected to MySQL server successfully")

    with connection.cursor() as cursor:
        # Create database if not exists
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS `{db_params['database']}` CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
        print(f"Database '{db_params['database']}' created or already exists")

    connection.close()

except Exception as e:
    print(f"Failed to connect to MySQL server: {e}")
    exit(1)

# Now test the database connection with SQLAlchemy
try:
    from database import engine
    with engine.connect() as conn:
        print("SQLAlchemy database connection successful")

    # Test table creation
    from database import create_tables
    create_tables()
    print("Database tables created successfully")

    # Test database initialization
    from database import init_database
    init_database()
    print("Database initialization completed successfully")

except Exception as e:
    print(f"Error during database operations: {e}")
    import traceback
    traceback.print_exc()
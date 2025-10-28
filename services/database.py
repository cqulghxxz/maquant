# services/database.py
import mysql.connector
import os
import logging

logger = logging.getLogger(__name__)

DB_CONFIG = {
    'host': os.getenv('MYSQL_HOST', 'maquant-mysql'),
    'port': int(os.getenv('MYSQL_PORT', 3306)),
    'user': os.getenv('MYSQL_USER', 'maquant'),
    'password': os.getenv('MYSQL_PASSWORD', 'maquant@lgh740729'),
    'database': os.getenv('MYSQL_DATABASE', 'maquant'),
    'charset': 'utf8mb4',
    'collation': 'utf8mb4_unicode_ci'
}

def get_db_connection():
    """获取数据库连接 - 与原函数完全一致"""
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        return connection
    except mysql.connector.Error as e:
        logger.error(f"数据库连接失败: {e}")
        return None
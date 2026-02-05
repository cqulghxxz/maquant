import mysql.connector
import os
import logging
from flask_sqlalchemy import SQLAlchemy

logger = logging.getLogger(__name__)

# MySQL 连接配置（原生连接）
DB_CONFIG = {
    'host': os.getenv('MYSQL_HOST', 'maquant-mysql'),
    'port': int(os.getenv('MYSQL_PORT', 3306)),
    'user': os.getenv('MYSQL_USER', 'maquant'),
    'password': os.getenv('MYSQL_PASSWORD', 'maquant@lgh740729'),
    'database': os.getenv('MYSQL_DATABASE', 'maquant'),
    'charset': 'utf8mb4',
    'collation': 'utf8mb4_unicode_ci'
}

# Flask-SQLAlchemy 实例
db = SQLAlchemy()

def get_db_connection():
    """获取数据库连接 - 与原函数完全一致"""
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        return connection
    except mysql.connector.Error as e:
        logger.error(f"数据库连接失败: {e}")
        return None

def configure_app(app):
    """配置应用的数据库设置 - 统一管理所有数据库配置"""
    app.config['SQLALCHEMY_DATABASE_URI'] = (
        f"mysql+mysqlconnector://"
        f"{os.getenv('DB_USER', 'maquant')}:"
        f"{os.getenv('DB_PASSWORD', 'maquant@lgh740729')}@"
        f"{os.getenv('DB_HOST', 'maquant-mysql')}:"
        f"{os.getenv('DB_PORT', '3306')}/"
        f"{os.getenv('DB_NAME', 'maquant')}"
    )
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SQLALCHEMY_ENGINE_OPTIONS'] = {
        'pool_recycle': 300,
        'pool_pre_ping': True
    }
    db.init_app(app)

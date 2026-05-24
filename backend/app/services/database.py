"""
数据库服务 - MySQL连接管理

提供两种数据库连接方式：
1. 原生mysql.connector连接 - 用于CLI和后台任务
2. Flask-SQLAlchemy连接 - 用于Web应用

依赖环境变量：
- DB_HOST: 数据库主机
- DB_PORT: 数据库端口（默认3306）
- DB_USER: 数据库用户
- DB_PASSWORD: 数据库密码
- DB_NAME: 数据库名称
"""

import mysql.connector
import os
import logging
from flask_sqlalchemy import SQLAlchemy

logger = logging.getLogger(__name__)

# MySQL 连接配置（原生连接）- 统一使用 DB_* 环境变量命名
DB_CONFIG = {
    'host': os.getenv('DB_HOST'),
    'port': int(os.getenv('DB_PORT', 3306)),
    'user': os.getenv('DB_USER'),
    'password': os.getenv('DB_PASSWORD'),
    'database': os.getenv('DB_NAME'),
    'charset': 'utf8mb4',
    'collation': 'utf8mb4_unicode_ci'
}

# Flask-SQLAlchemy 实例（用于Flask应用）
db = SQLAlchemy()


def validate_db_config():
    """
    验证数据库配置是否完整

    检查必需的环境变量是否已设置：
    - DB_HOST: 数据库主机地址
    - DB_USER: 数据库用户名
    - DB_PASSWORD: 数据库密码
    - DB_NAME: 数据库名称

    Returns:
        None

    Raises:
        EnvironmentError: 当缺少必需的环境变量时抛出
    """
    required_vars = ['DB_HOST', 'DB_USER', 'DB_PASSWORD', 'DB_NAME']

    missing_vars = [var for var in required_vars if not os.getenv(var)]
    if missing_vars:
        raise EnvironmentError(
            f"数据库配置不完整！缺少以下环境变量: {', '.join(missing_vars)}\n"
            "请在 .env 文件中配置或设置环境变量后再启动应用。"
        )
    logger.info("✅ 数据库配置验证通过")


def get_db_connection():
    """
    获取原生MySQL数据库连接

    用于CLI工具和后台任务，获取独立的数据库连接。

    Returns:
        mysql.connector.connection: 数据库连接对象
        None: 当配置不完整或连接失败时返回None
    """
    try:
        validate_db_config()
        connection = mysql.connector.connect(**DB_CONFIG)
        return connection
    except EnvironmentError as e:
        logger.error(f"数据库配置错误: {e}")
        return None
    except mysql.connector.Error as e:
        logger.error(f"数据库连接失败: {e}")
        return None


def configure_app(app):
    """
    配置Flask应用的数据库连接

    初始化SQLAlchemy，配置连接池参数：
    - pool_recycle: 300秒回收连接
    - pool_pre_ping: 使用前检测连接有效性

    Args:
        app: Flask应用实例

    Raises:
        EnvironmentError: 当配置不完整时抛出
    """
    try:
        validate_db_config()
        app.config['SQLALCHEMY_DATABASE_URI'] = (
            f"mysql+mysqlconnector://"
            f"{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}"
            f"@{os.getenv('DB_HOST')}:{os.getenv('DB_PORT', '3306')}"
            f"/{os.getenv('DB_NAME')}"
        )
        app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
        app.config['SQLALCHEMY_ENGINE_OPTIONS'] = {
            'pool_recycle': 300,
            'pool_pre_ping': True
        }
        db.init_app(app)
        logger.info("✅ Flask数据库配置成功")
    except EnvironmentError as e:
        logger.error(f"Flask数据库配置失败: {e}")
        raise
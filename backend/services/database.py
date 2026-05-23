import mysql.connector
import os
import logging
from flask_sqlalchemy import SQLAlchemy

logger = logging.getLogger(__name__)

# MySQL 连接配置（原生连接）- 支持两种环境变量命名
DB_CONFIG = {
    'host': os.getenv('MYSQL_HOST') or os.getenv('DB_HOST'),
    'port': int(os.getenv('MYSQL_PORT', os.getenv('DB_PORT', 3306))),
    'user': os.getenv('MYSQL_USER') or os.getenv('DB_USER'),
    'password': os.getenv('MYSQL_PASSWORD') or os.getenv('DB_PASSWORD'),
    'database': os.getenv('MYSQL_DATABASE') or os.getenv('DB_NAME'),
    'charset': 'utf8mb4',
    'collation': 'utf8mb4_unicode_ci'
}

# Flask-SQLAlchemy 实例
db = SQLAlchemy()

def validate_db_config():
    """验证数据库配置是否完整，防止敏感信息硬编码"""
    # 支持两种环境变量命名
    host = os.getenv('MYSQL_HOST') or os.getenv('DB_HOST')
    user = os.getenv('MYSQL_USER') or os.getenv('DB_USER')
    password = os.getenv('MYSQL_PASSWORD') or os.getenv('DB_PASSWORD')
    database = os.getenv('MYSQL_DATABASE') or os.getenv('DB_NAME')
    
    missing_vars = []
    if not host:
        missing_vars.append('MYSQL_HOST 或 DB_HOST')
    if not user:
        missing_vars.append('MYSQL_USER 或 DB_USER')
    if not password:
        missing_vars.append('MYSQL_PASSWORD 或 DB_PASSWORD')
    if not database:
        missing_vars.append('MYSQL_DATABASE 或 DB_NAME')
        
    if missing_vars:
        raise EnvironmentError(
            f"数据库配置不完整！缺少以下环境变量: {', '.join(missing_vars)}\n"
            "请在 .env 文件中配置或设置环境变量后再启动应用。"
        )
    logger.info("✅ 数据库配置验证通过")

def get_db_connection():
    """获取数据库连接 - 与原函数完全一致"""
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
    """配置应用的数据库设置 - 统一管理所有数据库配置"""
    try:
        validate_db_config()
        app.config['SQLALCHEMY_DATABASE_URI'] = (
            f"mysql+mysqlconnector://"
            f"{os.getenv('DB_USER') or os.getenv('MYSQL_USER')}:"
            f"{os.getenv('DB_PASSWORD') or os.getenv('MYSQL_PASSWORD')}@"
            f"{os.getenv('DB_HOST') or os.getenv('MYSQL_HOST')}:"
            f"{os.getenv('DB_PORT') or os.getenv('MYSQL_PORT', '3306')}/"
            f"{os.getenv('DB_NAME') or os.getenv('MYSQL_DATABASE')}"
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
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

# Flask-SQLAlchemy 实例
db = SQLAlchemy()

def validate_db_config():
    """验证数据库配置是否完整，防止敏感信息硬编码"""
    required_vars = ['DB_HOST', 'DB_USER', 'DB_PASSWORD', 'DB_NAME']
    
    missing_vars = [var for var in required_vars if not os.getenv(var)]
    if missing_vars:
        raise EnvironmentError(
            f"数据库配置不完整！缺少以下环境变量: {', '.join(missing_vars)}\n"
            "请在 .env 文件中配置或设置环境变量后再启动应用。"
        )
    logger.info("✅ 数据库配置验证通过")

def get_db_connection():
    """获取数据库连接"""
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
    """配置应用的数据库设置"""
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
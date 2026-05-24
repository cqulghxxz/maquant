"""
MAQuant Backend Application
"""

import os
import atexit
from flask import Flask
from .services.database import db, validate_db_config
from .services.scheduler import start_price_scheduler, stop_price_scheduler
import logging

logger = logging.getLogger(__name__)


def create_app():
    """应用工厂函数"""
    app = Flask(__name__)
    
    # 验证数据库配置
    try:
        validate_db_config()
    except EnvironmentError as e:
        logger.error(f"应用初始化失败: {e}")
        raise
    
    # 数据库配置 - 从环境变量获取，不硬编码密码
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
    app.config['JSON_AS_ASCII'] = False
    
    # 初始化数据库
    db.init_app(app)
    
    # 注册蓝图
    from .routes import api
    app.register_blueprint(api)
    
    # 启动价格更新调度器（每3分钟更新一次）
    interval = int(os.getenv('PRICE_UPDATE_INTERVAL', 180))  # 默认180秒
    start_price_scheduler(interval)
    
    # 应用退出时停止调度器
    atexit.register(stop_price_scheduler)
    
    logger.info("MAQuant应用初始化完成")
    
    return app


__all__ = ['create_app', 'db']
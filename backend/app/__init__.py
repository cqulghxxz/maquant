"""
MAQuant Backend Application
"""

from flask import Flask
from services.database import db
import logging

logger = logging.getLogger(__name__)


def create_app():
    """应用工厂函数"""
    app = Flask(__name__)
    
    # 配置
    app.config['JSON_AS_ASCII'] = False
    
    # 初始化数据库
    db.init_app(app)
    
    # 注册蓝图
    from .routes import api
    app.register_blueprint(api)
    
    logger.info("MAQuant应用初始化完成")
    
    return app


__all__ = ['create_app', 'db']

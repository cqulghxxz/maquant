"""
MAQuant Backend Application
"""

import os
from flask import Flask
from services.database import db
import logging

logger = logging.getLogger(__name__)


def create_app():
    """应用工厂函数"""
    app = Flask(__name__)
    
    # 数据库配置
    db_user = os.getenv('DB_USER', 'maquant')
    db_password = os.getenv('DB_PASSWORD', 'maquant@lgh740729')
    db_host = os.getenv('DB_HOST', 'maquant-mysql')
    db_port = os.getenv('DB_PORT', '3306')
    db_name = os.getenv('DB_NAME', 'maquant')
    
    app.config['SQLALCHEMY_DATABASE_URI'] = (
        f"mysql+mysqlconnector://"
        f"{db_user}:{db_password}@{db_host}:{db_port}/{db_name}"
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
    
    logger.info("MAQuant应用初始化完成")
    
    return app


__all__ = ['create_app', 'db']

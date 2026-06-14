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
    """应用工厂函数（单容器版：同时提供 API 与前端静态资源）"""
    # 优先使用同目录下的 dist/（或 static/）作为前端静态文件根
    static_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'static')
    static_dir = os.path.normpath(static_dir)

    app = Flask(
        __name__,
        static_folder=static_dir if os.path.isdir(static_dir) else None,
        static_url_path='/'
    )

    # 验证数据库配置
    try:
        validate_db_config()
    except EnvironmentError as e:
        logger.error(f"应用初始化失败: {e}")
        raise

    # 数据库配置 - 从环境变量获取
    app.config['SQLALCHEMY_DATABASE_URI'] = (
        f"mysql+mysqlconnector://"
        f"{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}"
        f"@{os.getenv('DB_HOST', '127.0.0.1')}:{os.getenv('DB_PORT', '3306')}"
        f"/{os.getenv('DB_NAME', 'maquant')}"
    )
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SQLALCHEMY_ENGINE_OPTIONS'] = {
        'pool_recycle': 300,
        'pool_pre_ping': True
    }
    app.config['JSON_AS_ASCII'] = False

    # 初始化数据库
    db.init_app(app)

    # 注册 API 蓝图（/api/*）
    from .routes import api
    app.register_blueprint(api)

    # 前端 SPA 路由：所有未匹配的 GET 请求回退到 index.html
    @app.route('/', defaults={'path': ''}, methods=['GET'])
    @app.route('/<path:path>', methods=['GET'])
    def serve_frontend(path):
        """前端 SPA 入口。找不到静态文件时回退到 index.html"""
        if app.static_folder:
            # 明确请求具体文件（含扩展名）→ 直接返回
            if '.' in os.path.basename(path):
                return app.send_static_file(path)
            # 否则回退到 index.html（Vue Router history 模式）
            return app.send_static_file('index.html')
        return (
            "MAQuant 后端已就绪，但未检测到前端构建产物。\n"
            "请先执行：cd frontend && npm install && npm run build\n",
            200,
            {'Content-Type': 'text/plain; charset=utf-8'}
        )

    # 启动价格更新调度器（每3分钟更新一次）
    interval = int(os.getenv('PRICE_UPDATE_INTERVAL', 180))
    start_price_scheduler(interval)

    atexit.register(stop_price_scheduler)

    logger.info("MAQuant应用初始化完成")

    return app


__all__ = ['create_app', 'db']
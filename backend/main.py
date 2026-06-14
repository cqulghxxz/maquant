"""
MAQuant 单容器入口：Flask + 前端静态资源统一监听 8080
"""
from app import create_app
import logging
import os

if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO, format='[%(asctime)s] %(levelname)s %(name)s: %(message)s')
    app = create_app()
    logger = logging.getLogger(__name__)
    port = int(os.getenv('FLASK_PORT', '8080'))
    logger.info(f"MAQuant 系统启动完成 · 监听 0.0.0.0:{port}")
    app.run(host='0.0.0.0', port=port, debug=False)

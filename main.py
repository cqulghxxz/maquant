from core.app_factory import create_app
import logging

if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    app = create_app()
    logger = logging.getLogger(__name__)
    logger.info("🎉 MAQuant系统启动完成")
    app.run(host='0.0.0.0', port=5000, debug=True)
import os
from flask import Flask
import logging
from services.database import db, configure_app
from config import get_config

logger = logging.getLogger(__name__)

def create_app(env=None):
    """创建Flask应用 - 使用新的配置管理系统"""
    
    # 获取配置
    config = get_config(env)
    
    # 现在core在backend目录内，所以向上三级就是项目根目录
    base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    
    app = Flask(__name__,
                static_folder=os.path.join(base_dir, 'static'),
                static_url_path='/static',
                template_folder=os.path.join(base_dir, 'templates'))
    
    # 应用配置
    app.config.from_object(config)
    
    # 配置日志
    logging.basicConfig(
        level=getattr(logging, config.LOG_LEVEL),
        format=config.LOG_FORMAT
    )
    
    # 使用统一的数据库配置
    configure_app(app)
    
    # CORS支持
    @app.after_request
    def after_request(response):
        response.headers.update({
            'Access-Control-Allow-Origin': '*',
            'Access-Control-Allow-Headers': 'Content-Type,Authorization',
            'Access-Control-Allow-Methods': 'GET,PUT,POST,DELETE,OPTIONS'
        })
        return response

    # 统一注册所有路由
    from app.routes import register_routes
    register_routes(app)
    
    # 启动投资组合监控器
    try:
        from app.portfolio.monitor import start_portfolio_monitoring
        start_portfolio_monitoring()
        logger.info("🎯 投资组合监控器启动成功")
    except Exception as e:
        logger.warning(f"⚠️ 投资组合监控器启动失败: {e}")
    
    return app

def load_all_modules(app):
    """一键加载所有业务模块"""
    modules = [
        ('auth', 'init_auth_routes'),
        ('portfolio', 'init_portfolio_routes'), 
        ('rebalancing', 'init_rebalancing_routes'),
        ('signal_engine', 'signal_bp', 'blueprint'),  # 新增信号路由
        ('risk', 'init_risk_routes'),
        ('investment', 'init_investment_routes'),
        ('messaging', 'messages_bp', 'blueprint'),
        ('trading', 'trading_bp', 'blueprint'),
        ('routes', 'init_main_routes'),
        ('api', 'api_bp', 'blueprint'),  # 新增API路由
    ]
    
    for module_info in modules:
        try:
            module_name = module_info[0]
            
            if module_name == 'signal_engine' and len(module_info) == 3 and module_info[2] == 'blueprint':
                # 注册信号路由蓝图
                from app.signal_engine.routes import signal_bp
                app.register_blueprint(signal_bp, url_prefix='/api/signals')
                logger.info("✅ 信号路由加载成功")
            else:
                # 原有逻辑保持不变
                if module_name == 'routes':
                    module_obj = __import__(f'app.{module_name}', fromlist=[module_info[1]])
                else:
                    module_obj = __import__(f'app.{module_name}.routes', fromlist=[module_info[1]])
                
                if len(module_info) == 3 and module_info[2] == 'blueprint':
                    bp = getattr(module_obj, module_info[1])
                    app.register_blueprint(bp, url_prefix="/api")
                else:
                    init_func = getattr(module_obj, module_info[1])
                    init_func(app)
                    
                logger.info(f"✅ {module_name} 加载成功")
                
        except Exception as e:
            logger.warning(f"⚠️ {module_name} 加载失败: {e}")

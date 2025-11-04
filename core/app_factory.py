import os
from flask import Flask
import logging
from app.extensions import db

logger = logging.getLogger(__name__)

def create_app():
    """创建Flask应用 - 修复模板路径"""
    # core在根目录，所以向上两级就是项目根目录
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    
    app = Flask(__name__,
                static_folder=os.path.join(base_dir, 'static'),
                static_url_path='/static',
                template_folder=os.path.join(base_dir, 'templates'))  # 🎯 关键修复
    
    app.secret_key = os.getenv('SECRET_KEY', 'maquant-secret-key-2024')
    
    # 数据库配置
    app.config['SQLALCHEMY_DATABASE_URI'] = (
        f"mysql+mysqlconnector://"
        f"{os.getenv('DB_USER', 'maquant')}:"
        f"{os.getenv('DB_PASSWORD', 'maquant@lgh740729')}@"
        f"{os.getenv('DB_HOST', 'maquant-mysql')}:"
        f"{os.getenv('DB_PORT', '3306')}/"
        f"{os.getenv('DB_NAME', 'maquant')}"
    )
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SQLALCHEMY_ENGINE_OPTIONS'] = {
        'pool_recycle': 300,
        'pool_pre_ping': True
    }
    
    # 初始化数据库
    db.init_app(app)
    
    # CORS支持
    @app.after_request
    def after_request(response):
        response.headers.update({
            'Access-Control-Allow-Origin': '*',
            'Access-Control-Allow-Headers': 'Content-Type,Authorization',
            'Access-Control-Allow-Methods': 'GET,PUT,POST,DELETE,OPTIONS'
        })
        return response

    # 核心路由
    @app.route('/')
    def root():
        from flask import render_template, session, redirect
        if 'user_id' in session:
            return render_template('index.html',
                                 username=session.get('username'),
                                 role=session.get('role'))
        return redirect("/login")    

    # 动态加载所有业务模块
    load_all_modules(app)
    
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

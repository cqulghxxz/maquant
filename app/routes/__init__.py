"""
路由聚合模块
集中导入和导出所有业务路由
"""

# 从业务模块导入蓝图，而不是从已删除的api目录
from app.messaging.routes import messages_bp
from app.trading.routes import trading_bp

# 从业务模块导入路由初始化函数
from app.auth.routes import init_auth_routes
from app.portfolio.routes import init_portfolio_routes
from app.rebalancing.routes import init_rebalancing_routes
from app.risk.routes import init_risk_routes
from app.investment.routes import init_investment_routes
from app.routes.main import init_main_routes

# 导出所有路由初始化函数和蓝图
__all__ = [
    'init_main_routes',
    'init_auth_routes', 
    'init_portfolio_routes',
    'init_rebalancing_routes',
    'init_risk_routes',
    'init_investment_routes',
    'messages_bp',
    'trading_bp'
]

# 保持向后兼容的注册函数
def register_blueprints(app):
    """注册所有蓝图（兼容旧版本）"""
    app.register_blueprint(messages_bp, url_prefix='/api')
    app.register_blueprint(trading_bp, url_prefix='/api')
    
    import logging
    logger = logging.getLogger(__name__)
    logger.info("所有蓝图注册完成")
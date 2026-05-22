"""
统一路由注册器

负责集中管理所有路由模块的注册
"""

def register_routes(app):
    """注册所有路由模块"""
    
    # 注册功能模块路由（从各模块内部注册）
    from app.auth.routes import init_auth_routes as register_auth
    from app.investment.routes import init_investment_routes as register_investment
    from app.portfolio.routes import init_portfolio_routes as register_portfolio
    from app.messaging.routes import messages_bp
    from app.signal_engine.routes import signal_bp
    from app.rebalancing.routes import init_rebalancing_routes as register_rebalancing
    from app.trading.routes import trading_bp, init_trading_routes as register_trading
    from app.risk.routes import init_risk_routes as register_risk
    from .main import register_routes as register_main
    
    # 注册主路由
    register_main(app)
    
    # 注册功能模块路由（装饰器模式）
    register_auth(app)
    register_investment(app)
    register_portfolio(app)
    register_rebalancing(app)
    register_trading(app)
    register_risk(app)
    
    # 注册蓝图（Blueprint模式）
    app.register_blueprint(messages_bp, url_prefix='/api')
    app.register_blueprint(signal_bp, url_prefix='/api/signals')
    
    print("✅ 所有路由模块已成功注册")

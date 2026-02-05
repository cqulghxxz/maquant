"""
统一路由注册器

负责集中管理所有路由模块的注册
"""

def register_routes(app):
    """注册所有路由模块"""
    
    # 导入并注册各个模块的路由
    from . import auth, investment, portfolio, messaging, signal_engine, api, rebalancing, trading, risk, main
    
    # 注册主路由
    main.register_routes(app)
    
    # 注册API路由
    api.register_routes(app)
    
    # 注册功能模块路由
    auth.register_routes(app)
    investment.register_routes(app)
    portfolio.register_routes(app)
    messaging.register_routes(app)
    signal_engine.register_routes(app)
    rebalancing.register_routes(app)
    trading.register_routes(app)
    risk.register_routes(app)
    
    print("✅ 所有路由模块已成功注册")

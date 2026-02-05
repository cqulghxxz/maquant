def init_investment_routes(app):
    """初始化投资路由"""
    @app.route('/api/investment/overview')
    def investment_overview():
        from flask import jsonify
        return jsonify({"status": "investment module working"})
    
    print("✅ investment路由加载成功")

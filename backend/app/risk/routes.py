def init_risk_routes(app):
    """初始化风险路由"""
    @app.route('/api/risk/dashboard')
    def risk_dashboard():
        from flask import jsonify
        return jsonify({"status": "risk module working"})
    
    print("✅ risk路由加载成功")

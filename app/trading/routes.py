from flask import Blueprint
from services.database import get_db_connection

trading_bp = Blueprint('trading', __name__)

@trading_bp.route('/trading/execute')
def execute_trade():
    return {"status": "trading module working"}

def init_trading_routes(app):
    """初始化交易路由"""
    app.register_blueprint(trading_bp, url_prefix='/api')
    print("✅ trading蓝图注册成功")

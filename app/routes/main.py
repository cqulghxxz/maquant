from flask import render_template, jsonify, session, redirect
from datetime import datetime, timezone
import logging
from services.database import get_db_connection
from app.portfolio.price_service import price_service

logger = logging.getLogger(__name__)

def init_main_routes(app):
    """初始化主路由"""
    
    @app.route('/')
    def index():
        """主页面 - 需要登录"""
        if 'user_id' not in session:
            return redirect('/login')
        
        logger.info(f"用户 {session.get('username')} 访问主页")
        
        # 角色名称映射
        role_mapping = {
            'admin': '管理员',
            'viewer': '查看者', 
            'user': '普通用户'
        }
        
        user_role = session.get('role', 'user')
        role_display = role_mapping.get(user_role, user_role)
        
        try:
            return render_template('index.html', 
                                 username=session.get('username'),
                                 role=role_display)
        except Exception as e:
            logger.error(f"渲染模板失败: {e}")
            return f"模板渲染错误: {e}", 500

    @app.route('/health')
    @app.route('/api/health')
    def health_check():
        """健康检查 - 公开访问"""
        try:
            connection = get_db_connection()
            if connection:
                connection.close()
                return jsonify({'status': 'healthy', 'database': 'connected'})
            else:
                return jsonify({'status': 'unhealthy', 'database': 'disconnected'}), 503
        except Exception as e:
            return jsonify({'status': 'unhealthy', 'error': str(e)}), 503

    @app.route('/api/system/status')
    def system_status():
        """系统状态检查"""
        try:
            connection = get_db_connection()
            db_status = 'connected' if connection else 'disconnected'
            
            if connection:
                cursor = connection.cursor()
                cursor.execute("SELECT COUNT(*) as total, COUNT(last_price_update) as updated FROM strategic_etfs")
                result = cursor.fetchone()
                price_status = f"{result[1]}/{result[0]}"
                cursor.close()
                connection.close()
            else:
                price_status = "unknown"
            
            akshare_available = getattr(price_service, 'AKSHARE_AVAILABLE', False)
            
            return jsonify({
                'status': 'healthy',
                'database': db_status,
                'price_update': price_status,
                'akshare_available': akshare_available,
                'data_source': 'akshare' if akshare_available else 'simulation',
                'timestamp': datetime.now(timezone.utc).isoformat(),
                'user': {
                    'username': session.get('username'),
                    'role': session.get('role')
                }
            })
        except Exception as e:
            return jsonify({'status': 'error', 'error': str(e)}), 500
from flask import jsonify, request, session, render_template
from datetime import datetime, timedelta
import logging
from services.database import get_db_connection
from werkzeug.security import check_password_hash

logger = logging.getLogger(__name__)

def init_auth_routes(app):
    """初始化认证路由"""
    
    @app.route('/login', methods=['GET', 'POST'])
    def login():
        """登录页面"""
        if request.method == 'POST':
            return handle_login(request)
        return render_template('login.html')

    @app.route('/api/auth/login', methods=['POST'])
    def api_login():
        """API登录端点"""
        return handle_login(request, is_api=True)

    @app.route('/api/auth/logout', methods=['POST'])
    def logout():
        """退出登录"""
        session.clear()
        return jsonify({'success': True, 'message': '已退出登录'})

    @app.route('/api/auth/status', methods=['GET'])
    def check_auth():
        """检查认证状态"""
        if 'user_id' in session:
            return jsonify({
                'authenticated': True,
                'user': {
                    'username': session.get('username'),
                    'display_name': session.get('display_name', session.get('username')),  # 确保有显示名称
                    'role': session.get('role')
                }
            })
        else:
            return jsonify({'authenticated': False})
    
    logger.info("✅ auth路由加载成功")

def handle_login(request, is_api=False):
    """处理登录逻辑"""
    try:
        data = request.get_json() if is_api else request.form
        username = data.get('username')
        password = data.get('password')
        
        if not username or not password:
            return jsonify({'error': '用户名和密码不能为空'}), 400
        
        conn = get_db_connection()
        if not conn:
            return jsonify({'error': '数据库连接失败'}), 500
        
        cursor = conn.cursor(dictionary=True)
        
        try:
            cursor.execute(
                "SELECT * FROM users WHERE username = %s AND is_active = 1",
                (username,)
            )
            user = cursor.fetchone()
            
            if user and check_password_hash(user['password_hash'], password):
                return handle_login_success(user, cursor, conn, is_api)
            else:
                return handle_login_failure(user, cursor, conn, is_api)
                
        except Exception as e:
            logger.error(f"数据库查询失败: {e}")
            return jsonify({'error': '登录失败'}), 500
        finally:
            conn.close()
            
    except Exception as e:
        logger.error(f"登录处理失败: {e}")
        return jsonify({'error': '登录失败'}), 500

def handle_login_success(user, cursor, conn, is_api):
    """处理登录成功"""
    session['user_id'] = user['id']
    session['username'] = user['username']
    display_name_map = {
        'admin': '管理员',
        'user': '用户',
        'viewer': '观察用户',
        'testuser': '测试用户'
        }
    session['display_name'] = display_name_map.get(user['username'], user['username'])    
    session['role'] = user['role']
    session['last_login'] = user['last_login'].isoformat() if user['last_login'] else None
    
    # 更新最后登录时间和重置尝试次数
    cursor.execute(
        "UPDATE users SET last_login = %s, login_attempts = 0 WHERE id = %s",
        (datetime.now(), user['id'])
    )
    conn.commit()
    
    logger.info(f"用户 {user['username']} 登录成功")
    
    response_data = {
        'success': True,
        'message': '登录成功',
        'user': {
            'id': user['id'],
            'username': user['username'],
            'role': user['role']
        }
    }
    
    return jsonify(response_data)

def handle_login_failure(user, cursor, conn, is_api):
    """处理登录失败"""
    if user:
        # 增加尝试次数
        cursor.execute(
            "UPDATE users SET login_attempts = login_attempts + 1 WHERE id = %s",
            (user['id'],)
        )
        conn.commit()
        
        # 检查是否锁定账户
        if user['login_attempts'] + 1 >= 5:
            lock_time = datetime.now() + timedelta(minutes=30)
            cursor.execute(
                "UPDATE users SET locked_until = %s WHERE id = %s",
                (lock_time, user['id'])
            )
            conn.commit()
            return jsonify({
                'success': False,
                'message': '账户因多次失败尝试已被锁定30分钟'
            })
    
    error_msg = '用户名或密码错误'
    return jsonify({
        'success': False,
        'message': error_msg
    })

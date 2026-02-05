"""
认证路由模块
"""

from flask import jsonify, request, session, render_template
from datetime import datetime, timedelta
import logging
from services.database import get_db_connection
from werkzeug.security import check_password_hash

logger = logging.getLogger(__name__)

def handle_login(request_data, is_api=False):
    """处理登录逻辑"""
    try:
        if is_api:
            data = request_data.get_json()
            username = data.get('username')
            password = data.get('password')
        else:
            username = request_data.form.get('username')
            password = request_data.form.get('password')
        
        if not username or not password:
            return jsonify({'success': False, 'message': '用户名和密码不能为空'}), 400
        
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        
        cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
        user = cursor.fetchone()
        
        if user and check_password_hash(user['password_hash'], password):
            # 登录成功
            session['user_id'] = user['id']
            session['username'] = user['username']
            session['display_name'] = user.get('display_name', user['username'])
            session['role'] = user.get('role', 'user')
            session['login_time'] = datetime.now().isoformat()
            
            logger.info(f"用户 {username} 登录成功")
            
            if is_api:
                return jsonify({
                    'success': True, 
                    'message': '登录成功',
                    'user': {
                        'username': user['username'],
                        'display_name': user.get('display_name', user['username']),
                        'role': user.get('role', 'user')
                    }
                })
            else:
                return jsonify({'success': True, 'message': '登录成功'})
        else:
            logger.warning(f"用户 {username} 登录失败")
            return jsonify({'success': False, 'message': '用户名或密码错误'}), 401
            
    except Exception as e:
        logger.error(f"登录处理错误: {e}")
        return jsonify({'success': False, 'message': '登录处理错误'}), 500
    finally:
        if 'conn' in locals():
            conn.close()

def register_routes(app):
    """注册认证路由"""
    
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
                    'display_name': session.get('display_name', session.get('username')),
                    'role': session.get('role')
                }
            })
        return jsonify({'authenticated': False})

    @app.route('/api/auth/register', methods=['POST'])
    def register():
        """用户注册"""
        try:
            data = request.get_json()
            username = data.get('username')
            password = data.get('password')
            email = data.get('email')
            
            if not username or not password or not email:
                return jsonify({'success': False, 'message': '用户名、密码和邮箱不能为空'}), 400
            
            conn = get_db_connection()
            cursor = conn.cursor(dictionary=True)
            
            # 检查用户名是否已存在
            cursor.execute("SELECT id FROM users WHERE username = %s", (username,))
            if cursor.fetchone():
                return jsonify({'success': False, 'message': '用户名已存在'}), 400
            
            # 创建新用户
            from werkzeug.security import generate_password_hash
            password_hash = generate_password_hash(password)
            
            cursor.execute("""
                INSERT INTO users (username, password_hash, email, display_name, role, created_at)
                VALUES (%s, %s, %s, %s, 'user', NOW())
            """, (username, password_hash, email, username))
            
            conn.commit()
            logger.info(f"新用户注册: {username}")
            
            return jsonify({'success': True, 'message': '注册成功'})
            
        except Exception as e:
            logger.error(f"用户注册错误: {e}")
            return jsonify({'success': False, 'message': '注册失败'}), 500
        finally:
            if 'conn' in locals():
                conn.close()
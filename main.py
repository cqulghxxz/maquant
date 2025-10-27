from flask import Flask, render_template, jsonify, request, session, redirect, url_for
import os
import mysql.connector
from datetime import datetime, time as dt_time, timedelta, timezone  # 修改：添加 timezone
import logging
import time
import threading
import random
import pandas as pd
from typing import Optional, Tuple
from werkzeug.security import check_password_hash
from app.rebalancing.engine import RebalancingEngine
from app.routes import messages_bp

# 配置日志 - 必须在最前面！
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# 尝试导入akshare，如果失败则使用模拟数据
try:
    import akshare as ak
    AKSHARE_AVAILABLE = True
    logger.info("AKShare模块加载成功，将使用真实数据")
except ImportError:
    AKSHARE_AVAILABLE = False
    logger.warning("AKShare模块未安装，将使用模拟数据")
except Exception as e:
    AKSHARE_AVAILABLE = False
    logger.error(f"AKShare加载异常: {e}")

# 获取项目根目录
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app = Flask(__name__, static_folder='static', static_url_path='/static')
app.register_blueprint(messages_bp, url_prefix="/api")
app.secret_key = os.getenv('SECRET_KEY', 'maquant-secret-key-2024')

# 手动添加CORS支持
@app.after_request
def after_request(response):
    response.headers.add('Access-Control-Allow-Origin', '*')
    response.headers.add('Access-Control-Allow-Headers', 'Content-Type,Authorization')
    response.headers.add('Access-Control-Allow-Methods', 'GET,PUT,POST,DELETE,OPTIONS')
    return response

# 数据库配置
DB_CONFIG = {
    'host': os.getenv('MYSQL_HOST', 'maquant-mysql'),
    'port': int(os.getenv('MYSQL_PORT', 3306)),
    'user': os.getenv('MYSQL_USER', 'maquant'),
    'password': os.getenv('MYSQL_PASSWORD', 'maquant@lgh740729'),
    'database': os.getenv('MYSQL_DATABASE', 'maquant'),
    'charset': 'utf8mb4',
    'collation': 'utf8mb4_unicode_ci'
}

def get_db_connection():
    """获取数据库连接"""
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        return connection
    except mysql.connector.Error as e:
        logger.error(f"数据库连接失败: {e}")
        return None

# ==================== 认证路由 ====================

@app.route('/login', methods=['GET', 'POST'])
def login():
    """登录页面"""
    if request.method == 'POST':
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')
        
        conn = get_db_connection()
        if not conn:
            return jsonify({'success': False, 'message': '数据库连接失败'})
        
        cursor = conn.cursor(dictionary=True)
        
        try:
            # 查询用户
            cursor.execute(
                "SELECT * FROM users WHERE username = %s AND is_active = 1",
                (username,)
            )
            user = cursor.fetchone()
            
            if user and check_password_hash(user['password_hash'], password):
                # 登录成功
                session['user_id'] = user['id']
                session['username'] = user['username']
                session['role'] = user['role']
                session['last_login'] = user['last_login'].isoformat() if user['last_login'] else None
                
                # 更新最后登录时间和重置尝试次数
                cursor.execute(
                    "UPDATE users SET last_login = %s, login_attempts = 0 WHERE id = %s",
                    (datetime.now(), user['id'])
                )
                conn.commit()
                
                return jsonify({
                    'success': True,
                    'message': '登录成功',
                    'user': {
                        'username': user['username'],
                        'role': user['role']
                    }
                })
            else:
                # 登录失败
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
                
                return jsonify({
                    'success': False,
                    'message': '用户名或密码错误'
                })
                
        except Exception as e:
            logger.error(f"登录处理失败: {e}")
            return jsonify({
                'success': False,
                'message': f'登录失败: {str(e)}'
            })
        finally:
            cursor.close()
            conn.close()
    
    # GET 请求 - 显示登录页面
    return render_template('login.html')

@app.route('/logout')
def logout():
    """退出登录"""
    session.clear()
    return jsonify({'success': True, 'message': '已退出登录'})

@app.route('/check-auth')
def check_auth():
    """检查认证状态"""
    if 'user_id' in session:
        return jsonify({
            'authenticated': True,
            'user': {
                'username': session.get('username'),
                'role': session.get('role')
            }
        })
    else:
        return jsonify({'authenticated': False})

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
    
    # 使用session中的角色，避免重复查询数据库
    user_role = session.get('role', 'user')
    role_display = role_mapping.get(user_role, user_role)
    
    try:
        return render_template('index.html', 
                             username=session.get('username'),
                             role=role_display)
    except Exception as e:
        logger.error(f"渲染模板失败: {e}")
        return f"模板渲染错误: {e}", 500

# ==================== 认证检查装饰器 ====================

def login_required(f):
    """登录要求装饰器"""
    from functools import wraps
    
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return jsonify({'error': '未授权访问，请先登录'}), 401
        return f(*args, **kwargs)
    return decorated_function

# ==================== 修复的价格获取模块 ====================

class WorkingPriceFetcher:
    def __init__(self):
        self.etf_mapping = {
            '159915.XSHE': 'sz159915',  # 易方达创业板ETF
            '159920.XSHE': 'sz159920',  # 华夏恒生ETF
            '510500.XSHG': 'sh510500',  # 南方中证500ETF
            '511260.XSHG': 'sh511260',  # 国泰上证国债ETF
            '513100.XSHG': 'sh513100',  # 国泰纳斯达克100ETF
            '510330.XSHG': 'sh510330',  # 工银沪深300ETF
        }
        
    def get_etf_price_with_change(self, symbol: str, max_retries: int = 2) -> Tuple[Optional[float], Optional[float], Optional[float]]:
        """获取 ETF 价格和涨跌幅 - 使用已验证可用的接口"""
        if symbol not in self.etf_mapping:
            logger.warning(f"未知的 ETF 代码: {symbol}")
            mock_price = self._get_mock_price(symbol)
            return mock_price, 0.0, 0.0
            
        ak_code = self.etf_mapping[symbol]
        
        for attempt in range(max_retries):
            try:
                # 方法1: 使用 fund_etf_category_sina 获取实时价格和涨跌幅
                price, change, percent = self._get_from_category_sina(ak_code)
                if price is not None:
                    logger.info(f"AKShare获取价格成功 {symbol}: {price}")
                    return price, change, percent
                    
                # 方法2: 使用 fund_etf_hist_sina 获取最新收盘价
                price = self._get_from_hist_sina(ak_code)
                if price is not None:
                    logger.info(f"AKShare获取价格成功 {symbol}: {price}")
                    return price, 0.0, 0.0  # 历史数据没有实时涨跌幅
                    
            except Exception as e:
                logger.debug(f"尝试 {attempt + 1} 失败 {symbol}: {e}")
                
            if attempt < max_retries - 1:
                wait_time = random.uniform(1, 3)
                logger.info(f"等待 {wait_time:.1f}秒后重试 {symbol}...")
                time.sleep(wait_time)
        
        # 所有尝试都失败，返回模拟价格
        mock_price = self._get_mock_price(symbol)
        logger.info(f"AKShare获取价格失败 {symbol}，使用模拟价格: {mock_price}")
        return mock_price, 0.0, 0.0
    
    def _get_from_category_sina(self, ak_code: str) -> Tuple[Optional[float], Optional[float], Optional[float]]:
        """从 fund_etf_category_sina 获取实时价格和涨跌幅"""
        try:
            etf_data = ak.fund_etf_category_sina(symbol='ETF基金')
            if not etf_data.empty:
                result = etf_data[etf_data['代码'] == ak_code]
                if not result.empty:
                    price = result['最新价'].iloc[0] if '最新价' in result.columns and pd.notna(result['最新价'].iloc[0]) else None
                    change = result['涨跌额'].iloc[0] if '涨跌额' in result.columns and pd.notna(result['涨跌额'].iloc[0]) else 0.0
                    percent = result['涨跌幅'].iloc[0] if '涨跌幅' in result.columns and pd.notna(result['涨跌幅'].iloc[0]) else 0.0
                    
                    if price is not None:
                        return float(price), float(change), float(percent)
        except Exception as e:
            logger.debug(f"fund_etf_category_sina 失败: {e}")
        return None, None, None
    
    def _get_from_hist_sina(self, ak_code: str) -> Optional[float]:
        """从 fund_etf_hist_sina 获取最新收盘价"""
        try:
            hist_data = ak.fund_etf_hist_sina(symbol=ak_code)
            if not hist_data.empty and 'close' in hist_data.columns:
                latest_price = hist_data['close'].iloc[-1]
                if pd.notna(latest_price):
                    return float(latest_price)
        except Exception as e:
            logger.debug(f"fund_etf_hist_sina 失败: {e}")
        return None
    
    def _get_mock_price(self, symbol: str) -> float:
        """生成模拟价格"""
        base_prices = {
            '159915.XSHE': 2.0,
            '159920.XSHE': 1.2,
            '510500.XSHG': 5.5,
            '511260.XSHG': 101.5,
            '513100.XSHG': 12.8,
            '510330.XSHG': 9.3
        }
        base_price = base_prices.get(symbol, 10.0)
        return round(base_price * random.uniform(0.99, 1.01), 3)

# 全局价格获取器实例
price_fetcher = WorkingPriceFetcher()

def fetch_realtime_price_akshare(etf_code):
    """
    使用修复的价格获取器获取ETF实时价格
    返回: (当前价格, 价格变动, 变动百分比)
    """
    try:
        # 使用新的价格获取器
        current_price, price_change, change_percent = price_fetcher.get_etf_price_with_change(etf_code)
        return current_price, price_change, change_percent
        
    except Exception as e:
        logger.error(f"AKShare获取价格失败 {etf_code}: {e}")
        return None, None, None

def fetch_realtime_price_simulation(etf_code):
    """
    模拟价格获取 - 作为备用方案
    """
    try:
        base_prices = {
            '159915.XSHE': 2.0,
            '159920.XSHE': 1.2, 
            '510500.XSHG': 5.5,
            '511260.XSHG': 101.5,
            '513100.XSHG': 12.8,
            '510330.XSHG': 9.3
        }
        base_price = base_prices.get(etf_code, 10.0)
        # 在基础价格附近随机波动
        current_price = round(base_price * random.uniform(0.99, 1.01), 3)
        price_change = round(current_price - base_price, 3)
        change_percent = round((price_change / base_price) * 100, 2)
        
        logger.info(f"模拟价格获取: {etf_code} -> {current_price}")
        return current_price, price_change, change_percent
        
    except Exception as e:
        logger.error(f"模拟价格获取失败 {etf_code}: {e}")
        return None, None, None

def get_all_etf_codes():
    """获取所有ETF代码"""
    try:
        connection = get_db_connection()
        if not connection:
            return []
        
        cursor = connection.cursor()
        cursor.execute("SELECT etf_code FROM strategic_etfs")
        etf_codes = [row[0] for row in cursor.fetchall()]
        
        cursor.close()
        connection.close()
        return etf_codes
    except Exception as e:
        logger.error(f"获取ETF代码失败: {e}")
        return []

def update_realtime_prices():
    """更新实时价格到数据库"""
    try:
        connection = get_db_connection()
        if not connection:
            return False
            
        cursor = connection.cursor()
        etf_codes = get_all_etf_codes()
        
        updated_count = 0
        akshare_success_count = 0
        
        for etf_code in etf_codes:
            # 首先尝试AKShare获取真实数据
            current_price, price_change, change_percent = fetch_realtime_price_akshare(etf_code)
            
            # 如果AKShare失败，使用备用方案
            if current_price is None:
                current_price, price_change, change_percent = fetch_realtime_price_simulation(etf_code)
                if current_price is None:
                    continue
            else:
                akshare_success_count += 1
            
            # 更新数据库 - 使用带时区的时间
            current_time = datetime.now(timezone.utc)  # 修改：使用带时区的时间
            cursor.execute("""
                UPDATE strategic_etfs 
                SET current_price = %s, 
                    price_change = %s,
                    change_percent = %s,
                    last_price_update = %s
                WHERE etf_code = %s
            """, (
                current_price,
                price_change,
                change_percent,
                current_time,  # 使用带时区的时间
                etf_code
            ))
            
            if cursor.rowcount > 0:
                updated_count += 1
        
        connection.commit()
        cursor.close()
        connection.close()
        
        # 更新持仓计算
        calculate_all_portfolio_metrics()
        
        # 记录数据源统计
        data_source = "真实数据" if akshare_success_count > 0 else "模拟数据"
        logger.info(f"实时价格更新完成: {updated_count}/{len(etf_codes)} ({data_source}: {akshare_success_count})")
        return True
        
    except Exception as e:
        logger.error(f"实时价格更新失败: {str(e)}")
        return False
    

# ==================== 持仓计算模块 ====================

def calculate_all_portfolio_metrics():
    """计算所有投资组合的持仓指标"""
    try:
        connection = get_db_connection()
        if not connection:
            return False
            
        cursor = connection.cursor()
        
        # 获取所有活跃的投资组合
        cursor.execute("SELECT id FROM strategic_portfolios WHERE status = 'active'")
        portfolios = [row[0] for row in cursor.fetchall()]
        
        cursor.close()
        connection.close()
        
        for portfolio_id in portfolios:
            calculate_portfolio_metrics(portfolio_id)
        
        return True
        
    except Exception as e:
        logger.error(f"计算组合指标失败: {str(e)}")
        return False

def calculate_portfolio_metrics(portfolio_id):
    """计算指定投资组合的持仓指标"""
    try:
        connection = get_db_connection()
        if not connection:
            return False
            
        cursor = connection.cursor()
        
        # 1. 获取股票总市值
        cursor.execute("""
            SELECT COALESCE(SUM(ph.quantity * e.current_price), 0)
            FROM portfolio_holdings ph
            JOIN strategic_etfs e ON ph.etf_id = e.id
            WHERE ph.portfolio_id = %s AND e.current_price IS NOT NULL
        """, (portfolio_id,))
        total_market_value = cursor.fetchone()[0] or 0
        
        # 2. 获取现金余额（在循环外部只获取一次）
        cursor.execute("SELECT total_balance FROM cash_accounts WHERE portfolio_id = %s", (portfolio_id,))
        cash_result = cursor.fetchone()
        cash_balance = cash_result[0] if cash_result else 0
        
        # 3. 计算总资产
        total_assets = total_market_value + cash_balance
        
        # 4. 更新组合总市值（使用总资产！）
        current_time = datetime.now(timezone.utc)  # 修改：使用带时区的时间
        cursor.execute("""
            UPDATE strategic_portfolios 
            SET current_value = %s,
                updated_at = %s
            WHERE id = %s
        """, (total_assets, current_time, portfolio_id))
        
        # 5. 更新峰值（使用总资产！）
        cursor.execute("""
            UPDATE strategic_portfolios 
            SET peak_value = GREATEST(COALESCE(peak_value, 0), %s)
            WHERE id = %s
        """, (total_assets, portfolio_id))
        
        # 6. 获取持仓详情
        cursor.execute("""
            SELECT 
                ph.id,
                ph.etf_id,
                ph.quantity,
                ph.avg_cost,
                e.etf_code,
                e.current_price,
                e.target_weight,
                e.tolerance_lower,
                e.tolerance_upper
            FROM portfolio_holdings ph
            JOIN strategic_etfs e ON ph.etf_id = e.id
            WHERE ph.portfolio_id = %s
        """, (portfolio_id,))
        
        holdings = cursor.fetchall()
        
        # 7. 更新每个持仓指标
        for holding in holdings:
            holding_id, etf_id, quantity, avg_cost, etf_code, current_price, target_weight, tol_lower, tol_upper = holding
            
            if current_price is not None and quantity is not None and avg_cost is not None:
                market_value = quantity * current_price
                
                # 计算权重（基于总资产）
                current_weight = market_value / total_assets if total_assets > 0 else 0
                        
                cost_value = quantity * avg_cost
                unrealized_pnl = market_value - cost_value
                unrealized_pnl_percent = (unrealized_pnl / cost_value) * 100 if cost_value > 0 else 0
                
                # 更新持仓表
                cursor.execute("""
                    UPDATE portfolio_holdings 
                    SET market_value = %s, 
                        current_weight = %s,
                        unrealized_pnl = %s,
                        unrealized_pnl_percent = %s,
                        updated_at = %s
                    WHERE id = %s
                """, (
                    market_value, 
                    current_weight, 
                    unrealized_pnl, 
                    unrealized_pnl_percent,
                    current_time,  # 使用相同的带时区时间
                    holding_id
                ))
        
        connection.commit()
        cursor.close()
        connection.close()
        
        logger.info(f"组合{portfolio_id}指标计算完成，总资产: {total_assets}")
        return True
        
    except Exception as e:
        logger.error(f"计算组合{portfolio_id}指标失败: {str(e)}")
        return False
# ==================== 受保护的路由 ====================


@app.route('/api/login', methods=['POST'])
def api_login():
    """API登录端点 - 专门用于前端API调用"""
    try:
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')
        
        if not username or not password:
            return jsonify({'error': '用户名和密码不能为空'}), 400
        
        conn = get_db_connection()
        if not conn:
            return jsonify({'error': '数据库连接失败'}), 500
        
        cursor = conn.cursor(dictionary=True)
        
        try:
            # 查询用户
            cursor.execute(
                "SELECT * FROM users WHERE username = %s AND is_active = 1",
                (username,)
            )
            user = cursor.fetchone()
            
            if user and check_password_hash(user['password_hash'], password):
                # 登录成功
                session['user_id'] = user['id']
                session['username'] = user['username']
                session['role'] = user['role']
                
                # 更新最后登录时间
                cursor.execute(
                    "UPDATE users SET last_login = %s, login_attempts = 0 WHERE id = %s",
                    (datetime.now(), user['id'])
                )
                conn.commit()
                
                logger.info(f"API用户 {username} 登录成功")
                return jsonify({
                    'message': '登录成功',
                    'user': {
                        'id': user['id'],
                        'username': user['username'],
                        'role': user['role']
                    }
                })
            else:
                return jsonify({'error': '用户名或密码错误'}), 401
                
        except Exception as e:
            logger.error(f"数据库查询失败: {e}")
            return jsonify({'error': '登录失败'}), 500
        finally:
            conn.close()
            
    except Exception as e:
        logger.error(f"API登录失败: {e}")
        return jsonify({'error': '登录失败'}), 500
@app.route('/api/portfolio/<int:portfolio_id>')
@login_required
def get_portfolio(portfolio_id):
    """获取投资组合数据（增强版，包含实时价格）"""
    try:
        connection = get_db_connection()
        if not connection:
            return jsonify({'error': '数据库连接失败'}), 500
        
        cursor = connection.cursor(dictionary=True)
        
        # 获取投资组合信息
        cursor.execute("SELECT * FROM strategic_portfolios WHERE id = %s", (portfolio_id,))
        portfolio = cursor.fetchone()
        
        if not portfolio:
            return jsonify({'error': '投资组合不存在'}), 404
        
        # 获取持仓信息（包含实时价格）
        cursor.execute("""
            SELECT 
                h.*, 
                e.etf_code, 
                e.etf_name, 
                e.asset_class,
                e.current_price,
                e.price_change,
                e.change_percent,
                e.target_weight,
                e.tolerance_lower,
                e.tolerance_upper,
                e.last_price_update
            FROM portfolio_holdings h 
            JOIN strategic_etfs e ON h.etf_id = e.id 
            WHERE h.portfolio_id = %s
            ORDER BY h.market_value DESC
        """, (portfolio_id,))
        holdings = cursor.fetchall()
        
        # 查询现金余额
        cursor.execute("SELECT total_balance FROM cash_accounts WHERE portfolio_id = %s", (portfolio_id,))
        cash_account = cursor.fetchone()
        cash_balance = cash_account['total_balance'] if cash_account else 0

        # 计算汇总信息
        stock_value = sum([h['market_value'] or 0 for h in holdings])
        total_value = stock_value + cash_balance
        total_holdings = len(holdings)
        total_pnl = total_value - portfolio['initial_capital']
        total_pnl_percent = (total_pnl / portfolio['initial_capital'] * 100) if portfolio['initial_capital'] > 0 else 0
        
        cursor.close()
        connection.close()
        
        # 修改：返回带时区的时间戳
        return jsonify({
            'portfolio': portfolio,
            'holdings': holdings,
            'summary': {
                'total_value': total_value,
                'total_holdings': total_holdings,
                'total_unrealized_pnl': total_pnl,
                'total_return_percent': total_pnl_percent,
                'last_updated': datetime.now(timezone.utc).isoformat()  # 带时区信息
            }
        })
        
    except Exception as e:
        logger.error(f"获取投资组合数据失败: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/calculate-weights', methods=['POST'])
@login_required
def calculate_weights():
    """计算权重"""
    try:
        connection = get_db_connection()
        if not connection:
            return jsonify({'error': '数据库连接失败'}), 500
        
        cursor = connection.cursor()
        
        # 获取总投资价值（包含现金）
        cursor.execute("SELECT SUM(market_value) as total_value FROM portfolio_holdings WHERE portfolio_id = 1")
        stock_result = cursor.fetchone()
        stock_value = stock_result[0] if stock_result[0] else 0
        
        # 获取现金余额
        cursor.execute("SELECT total_balance FROM cash_accounts WHERE portfolio_id = 1")
        cash_result = cursor.fetchone()
        cash_balance = cash_result[0] if cash_result else 0
        
        total_value = stock_value + cash_balance  # 正确总值（股票+现金）
        
        # 更新每个持仓的权重
        cursor.execute("SELECT id, market_value FROM portfolio_holdings WHERE portfolio_id = 1")
        holdings = cursor.fetchall()
        
        for holding_id, market_value in holdings:
            weight = market_value / total_value
            cursor.execute("UPDATE portfolio_holdings SET current_weight = %s WHERE id = %s", (weight, holding_id))
        
        connection.commit()
        cursor.close()
        connection.close()
        
        return jsonify({'success': True, 'message': '权重计算完成'})
        
    except Exception as e:
        logger.error(f"权重计算失败: {e}")
        return jsonify({'error': str(e)}), 500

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

@app.route('/api/etfs')
@login_required
def get_etfs():
    """获取ETF列表"""
    try:
        connection = get_db_connection()
        if not connection:
            return jsonify({'error': '数据库连接失败'}), 500
        
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM strategic_etfs ORDER BY etf_code")
        etfs = cursor.fetchall()
        
        cursor.close()
        connection.close()
        
        return jsonify(etfs)
        
    except Exception as e:
        logger.error(f"获取ETF列表失败: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/prices/update-realtime', methods=['POST'])
@login_required
def api_update_realtime_prices():
    """手动触发实时价格更新"""
    success = update_realtime_prices()
    # 修改：返回带时区的时间戳
    return jsonify({
        'success': success,
        'message': '实时价格更新完成' if success else '实时价格更新失败',
        'timestamp': datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S')  # 带时区信息
    })

@app.route('/api/portfolio/<int:portfolio_id>/refresh-metrics', methods=['POST'])
@login_required
def api_refresh_portfolio_metrics(portfolio_id):
    """手动刷新组合指标"""
    success = calculate_portfolio_metrics(portfolio_id)
    # 修改：返回带时区的时间戳
    return jsonify({
        'success': success,
        'message': f'组合{portfolio_id}指标刷新完成' if success else f'组合{portfolio_id}指标刷新失败',
        'timestamp': datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S')  # 带时区信息
    })
@app.route('/api/system/status')
@login_required
def system_status():
    """系统状态检查"""
    try:
        connection = get_db_connection()
        db_status = 'connected' if connection else 'disconnected'
        if connection:
            # 检查价格更新状态
            cursor = connection.cursor()
            cursor.execute("SELECT COUNT(*) as total, COUNT(last_price_update) as updated FROM strategic_etfs")
            result = cursor.fetchone()
            price_status = f"{result[1]}/{result[0]}"
            cursor.close()
            connection.close()
        else:
            price_status = "unknown"
        
        # 修改：返回带时区的时间戳
        return jsonify({
            'status': 'healthy',
            'database': db_status,
            'price_update': price_status,
            'akshare_available': AKSHARE_AVAILABLE,
            'data_source': 'akshare' if AKSHARE_AVAILABLE else 'simulation',
            'timestamp': datetime.now(timezone.utc).isoformat(),  # 带时区信息
            'user': {
                'username': session.get('username'),
                'role': session.get('role')
            }
        })
    except Exception as e:
        return jsonify({'status': 'error', 'error': str(e)}), 500

@app.route('/api/system/data-source')
@login_required
def get_data_source():
    """获取数据源信息"""
    return jsonify({
        'akshare_available': AKSHARE_AVAILABLE,
        'data_source': 'akshare' if AKSHARE_AVAILABLE else 'simulation',
        'message': '使用真实数据' if AKSHARE_AVAILABLE else '使用模拟数据'
    })

# ==================== 简单定时任务 ====================

def simple_scheduler():
    """简单的定时任务实现"""
    last_update = datetime.now()
    
    while True:
        try:
            current_time = datetime.now()
            
            # 每5分钟更新一次价格
            if (current_time - last_update).total_seconds() >= 300:  # 300秒 = 5分钟
                logger.info("执行定时价格更新...")
                update_realtime_prices()
                last_update = current_time
            
            time.sleep(60)  # 每分钟检查一次
            
        except Exception as e:
            logger.error(f"定时任务执行失败: {e}")
            time.sleep(60)

# ==================== 应用启动初始化 ====================

def initialize_system():
    """系统初始化"""
    try:
        logger.info("正在初始化价格系统...")
        
        # 首次启动时更新价格
        update_realtime_prices()
        
        # 启动定时任务线程
        scheduler_thread = threading.Thread(target=simple_scheduler, daemon=True)
        scheduler_thread.start()
        
        logger.info("MAQuant系统初始化完成")
        
    except Exception as e:
        logger.error(f"系统初始化失败: {e}")

# 应用启动时初始化
initialize_system()


# ===== 再平衡引擎API =====
@app.route('/api/rebalancing/check')
@login_required
def check_rebalance():
    """检查再平衡条件"""
    try:
        engine = RebalancingEngine()
        result = engine.check_rebalance_conditions()
        return jsonify(result)
    except Exception as e:
        logger.error(f"再平衡检查失败: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/rebalancing/generate-plan', methods=['POST'])
@login_required
def generate_rebalance_plan():
    """生成再平衡计划"""
    try:
        data = request.get_json()
        trigger_type = data.get('trigger_type', 'THRESHOLD')
        
        engine = RebalancingEngine()
        check_result = engine.check_rebalance_conditions()
        
        if trigger_type == 'THRESHOLD' and not check_result['needs_rebalance']:
            return jsonify({
                'needs_rebalance': False,
                'message': '当前无需再平衡，所有权重均在容忍区间内',
                'plan': []
            })
        
        # 调用引擎生成真正的再平衡计划
        plan = engine.generate_rebalance_plan(
            check_result['deviations'], 
            check_result['total_value']
        )
        
        return jsonify(plan)
        
    except Exception as e:
        logger.error(f"生成再平衡计划失败: {e}")
        return jsonify({'error': str(e)}), 500
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)

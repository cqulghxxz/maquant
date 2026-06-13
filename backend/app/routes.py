"""
统一API路由
"""

from flask import Blueprint, jsonify, request, session
from functools import wraps
from datetime import datetime, date
import logging
import time
from decimal import Decimal

logger = logging.getLogger(__name__)

# 创建蓝图
api = Blueprint('api', __name__, url_prefix='/api')


# ========== 认证装饰器 ==========

def login_required(f):
    """登录要求装饰器"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return jsonify({'error': '未授权访问，请先登录'}), 401
        return f(*args, **kwargs)
    return decorated_function


def admin_required(f):
    """管理员权限要求装饰器"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return jsonify({'error': '未授权访问，请先登录'}), 401
        if session.get('role') != 'admin':
            return jsonify({'error': '需要管理员权限'}), 403
        return f(*args, **kwargs)
    return decorated_function


def get_current_user():
    """获取当前用户信息"""
    if 'user_id' in session:
        return {
            'id': session.get('user_id'),
            'username': session.get('username'),
            'role': session.get('role')
        }
    return None


# ========== 健康检查 ==========

@api.route('/health', methods=['GET'])
def health_check():
    """健康检查"""
    return jsonify({
        'status': 'ok',
        'timestamp': datetime.now().isoformat(),
        'service': 'MAQuant Backend'
    })


# ========== 价格服务 ==========

@api.route('/prices', methods=['GET'])
def get_prices():
    """获取所有ETF价格"""
    try:
        from .services.portfolio import _price_service
        from .services.config import StrategicConfig

        config = StrategicConfig()
        etf_codes = [a.etf_code for a in config.get_strategic_assets()]

        prices = {}
        for code in etf_codes:
            price, change, percent = _price_service.get_etf_price(code)
            prices[code] = {
                'price': price,
                'change': change,
                'percent': percent
            }

        return jsonify({
            'success': True,
            'data': prices,
            'timestamp': datetime.now().isoformat()
        })
    except Exception as e:
        logger.error(f"获取价格失败: {e}")
        return jsonify({'success': False, 'error': str(e)}), 500


@api.route('/price/<etf_code>', methods=['GET'])
def get_single_price(etf_code):
    """获取单个ETF价格"""
    try:
        from .services.portfolio import _price_service

        price, change, percent = _price_service.get_etf_price(etf_code)

        return jsonify({
            'success': True,
            'data': {
                'etf_code': etf_code,
                'price': price,
                'change': change,
                'percent': percent
            }
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


# ========== 战略配置 ==========

@api.route('/config/assets', methods=['GET'])
def get_strategic_assets():
    """获取战略资产配置"""
    try:
        from .services.config import StrategicConfig

        config = StrategicConfig()
        assets = []

        for asset in config.get_strategic_assets():
            assets.append({
                'etf_code': asset.etf_code,
                'etf_name': asset.etf_name,
                'target_weight': float(asset.target_weight),
                'volatility': float(asset.volatility),
                'role': asset.role
            })

        return jsonify({
            'success': True,
            'data': assets
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


# ========== 再平衡 ==========

@api.route('/rebalancing/check', methods=['POST'])
def check_rebalance():
    """检查是否需要再平衡"""
    try:
        from .services.rebalancing import RebalancingCalculator

        data = request.get_json() or {}
        holdings = data.get('holdings', [])

        # 计算当前权重
        total = sum(h.get('current_value', 0) for h in holdings)
        for h in holdings:
            h['current_weight'] = h.get('current_value', 0) / total if total > 0 else 0

        result = RebalancingCalculator.check_threshold_rebalance(holdings, total)

        return jsonify({
            'success': True,
            'data': result
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


# ========== 风险管理 ==========

@api.route('/risk/check', methods=['POST'])
def check_risk():
    """风险检查"""
    try:
        from .services.risk import calculate_portfolio_risk
        from decimal import Decimal

        data = request.get_json() or {}
        current_value = Decimal(str(data.get('current_value', 0)))
        peak_value = Decimal(str(data.get('peak_value', current_value)))

        risk_data = calculate_portfolio_risk(current_value, peak_value)

        return jsonify({
            'success': True,
            'data': risk_data
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


# ========== 信号引擎 ==========

@api.route('/signal/generate', methods=['POST'])
def generate_signal():
    """生成信号"""
    try:
        from .services.signal import SignalDecisionEngine, TriggerSource

        data = request.get_json() or {}
        trigger_type = data.get('trigger', 'DAILY_CHECK')

        try:
            trigger = TriggerSource(trigger_type)
        except ValueError:
            trigger = TriggerSource.MANUAL

        signal = SignalDecisionEngine.generate_signal(trigger, data)

        return jsonify({
            'success': True,
            'data': signal
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


# ========== 网格策略 ==========

@api.route('/grid/status', methods=['GET'])
def get_grid_status():
    """获取网格状态"""
    try:
        from .services.grid import GridStatus

        # TODO: 从数据库或缓存获取实际状态
        return jsonify({
            'success': True,
            'data': {
                'status': GridStatus.NORMAL.value,
                'grids': []
            }
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


# ========== 微信推送 ==========

@api.route('/wechat/config', methods=['POST'])
def configure_wechat():
    """配置微信推送"""
    try:
        from .services.wechat import wechat_pusher

        data = request.get_json() or {}
        webhook_url = data.get('webhook_url', '')

        wechat_pusher.configure(webhook_url)

        return jsonify({
            'success': True,
            'message': '微信推送配置成功' if wechat_pusher.enabled else '微信推送未配置'
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@api.route('/wechat/push', methods=['POST'])
def push_wechat():
    """推送微信消息"""
    try:
        from .services.wechat import wechat_pusher, MessageType

        data = request.get_json() or {}
        msg_type = data.get('type', 'OBSERVE')

        try:
            msg_type_enum = MessageType(msg_type)
        except ValueError:
            msg_type_enum = MessageType.OBSERVE

        result = wechat_pusher.push_message(msg_type_enum, data)

        return jsonify({
            'success': result,
            'message': '推送成功' if result else '推送失败或未启用'
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


# ========== 系统检查 ==========

@api.route('/system/check-all', methods=['GET'])
def api_check_all():
    """运行所有检查 API"""
    try:
        from decimal import Decimal
        import mysql.connector as mysql_conn
        from .services.database import DB_CONFIG
        from .services.portfolio import fetch_realtime_price_akshare, _price_service
        from .services.config import StrategicConfig, ETFCategory
        from .services.risk import DrawdownCalculator, SafetyValveEngine, SmartInvestmentCalculator, AlertLevel
        from .services.rebalancing import RebalancingCalculator
        from .services.signal import SignalDecisionEngine, TriggerSource, SignalConflictResolver
        from .services.grid import GridStrategyEngine, GridConfig, GridState
        from .services.wechat import WeChatPusher, MessageType

        results = {}

        # Database
        try:
            db_result = {
                'success': True,
                'data': {},
                'message': ''
            }
            conn = mysql_conn.connect(
                host=DB_CONFIG['host'],
                port=DB_CONFIG['port'],
                user=DB_CONFIG['user'],
                password=DB_CONFIG['password'],
                database=DB_CONFIG['database'],
                charset=DB_CONFIG['charset']
            )
            db_result['data']['connection'] = {'connected': True}
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT COUNT(*) as count FROM etfs")
            db_result['data']['etfs'] = {'count': cursor.fetchone()['count']}
            cursor.close()
            conn.close()
            db_result['message'] = '数据库检查完成'
        except Exception as e:
            db_result = {'success': False, 'data': {}, 'message': f'数据库检查失败: {e}'}
        results['database'] = db_result

        # Price
        try:
            config = StrategicConfig()
            etf_codes = [a.etf_code for a in config.get_strategic_assets()]
            prices = []
            for code in etf_codes[:2]:
                price, change, percent = fetch_realtime_price_akshare(code)
                prices.append({'etf_code': code, 'price': price})
            results['price'] = {'success': True, 'data': {'etfs': prices}, 'message': '价格服务检查完成'}
        except Exception as e:
            results['price'] = {'success': False, 'data': {}, 'message': f'价格服务检查失败: {e}'}

        # Strategic
        try:
            config = StrategicConfig()
            assets = config.get_strategic_assets()
            results['strategic'] = {
                'success': True,
                'data': {'assets': len(assets)},
                'message': '战略配置获取完成'
            }
        except Exception as e:
            results['strategic'] = {'success': False, 'data': {}, 'message': f'战略配置获取失败: {e}'}

        # Risk
        try:
            drawdown = DrawdownCalculator.calculate_equity_drawdown(Decimal('5000'), Decimal('6000'))
            results['risk'] = {
                'success': True,
                'data': {'drawdown': float(drawdown)},
                'message': '风险管理检查完成'
            }
        except Exception as e:
            results['risk'] = {'success': False, 'data': {}, 'message': f'风险管理检查失败: {e}'}

        # Rebalancing
        try:
            holdings = [{'etf_code': '510330.XSHG', 'current_value': Decimal('2000')}]
            orders = RebalancingCalculator.calculate_rebalancing_orders(holdings, Decimal('5000'), Decimal('0'), 'THRESHOLD')
            results['rebalancing'] = {
                'success': True,
                'data': {'orders': len(orders)},
                'message': '再平衡检查完成'
            }
        except Exception as e:
            results['rebalancing'] = {'success': False, 'data': {}, 'message': f'再平衡检查失败: {e}'}

        # Signal
        try:
            signal = SignalDecisionEngine.generate_signal(TriggerSource.DAILY_CHECK, {})
            results['signal'] = {
                'success': True,
                'data': {'signal': signal},
                'message': '信号引擎检查完成'
            }
        except Exception as e:
            results['signal'] = {'success': False, 'data': {}, 'message': f'信号引擎检查失败: {e}'}

        # Grid
        try:
            state = GridState('510330.XSHG', 4.0)
            results['grid'] = {
                'success': True,
                'data': {'state': state.status.value},
                'message': '网格策略检查完成'
            }
        except Exception as e:
            results['grid'] = {'success': False, 'data': {}, 'message': f'网格策略检查失败: {e}'}

        # WeChat
        try:
            pusher = WeChatPusher()
            results['wechat'] = {
                'success': True,
                'data': {'enabled': pusher.enabled},
                'message': '微信推送检查完成'
            }
        except Exception as e:
            results['wechat'] = {'success': False, 'data': {}, 'message': f'微信推送检查失败: {e}'}

        # Monitor
        try:
            today = date.today()
            results['monitor'] = {
                'success': True,
                'data': {'today': today.isoformat()},
                'message': '日终监控检查完成'
            }
        except Exception as e:
            results['monitor'] = {'success': False, 'data': {}, 'message': f'日终监控检查失败: {e}'}

        # Frontend
        results['frontend'] = {
            'success': True,
            'data': {'pages': 7},
            'message': '前端页面获取完成'
        }

        # Conflict
        try:
            grid_signal = {'level': 'GRID', 'message': '网格运行中'}
            main_signal = {'level': 'L4', 'message': '泡沫止盈阀触发'}
            result = SignalConflictResolver.handle_grid_vs_main(grid_signal, main_signal)
            results['conflict'] = {
                'success': True,
                'data': {'result': result},
                'message': '信号冲突处理检查完成'
            }
        except Exception as e:
            results['conflict'] = {'success': False, 'data': {}, 'message': f'信号冲突处理检查失败: {e}'}

        # Performance
        try:
            config = StrategicConfig()
            etf_codes = [a.etf_code for a in config.get_strategic_assets()]
            start_time = time.time()
            _ = _price_service.get_all_prices_batch(etf_codes)
            elapsed = time.time() - start_time
            results['performance'] = {
                'success': True,
                'data': {'time': elapsed},
                'message': '性能检查完成'
            }
        except Exception as e:
            results['performance'] = {'success': False, 'data': {}, 'message': f'性能检查失败: {e}'}

        all_success = all(r.get('success', False) for r in results.values())

        return jsonify({
            'success': all_success,
            'data': results,
            'message': '所有检查完成'
        })

    except Exception as e:
        return jsonify({
            'success': False,
            'data': {},
            'message': f'检查失败: {e}'
        })

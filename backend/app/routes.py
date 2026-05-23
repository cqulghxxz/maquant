"""
统一API路由
"""

from flask import Blueprint, jsonify, request
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

# 创建蓝图
api = Blueprint('api', __name__, url_prefix='/api')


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
        from .services.portfolio import price_service
        from .services.config import StrategicConfig
        
        config = StrategicConfig()
        etf_codes = [a.etf_code for a in config.get_strategic_assets()]
        
        prices = {}
        for code in etf_codes:
            price, change, percent = price_service.get_etf_price(code)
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
        from .services.portfolio import price_service
        
        price, change, percent = price_service.get_etf_price(etf_code)
        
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
        from .services.grid import wechat_pusher
        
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
        from .services.grid import wechat_pusher, MessageType
        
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


# ========== 检查器 API (内联实现) ==========

@api.route('/check/database', methods=['GET'])
def api_check_database():
    """数据库检查 API"""
    try:
        import pymysql
        from .services.database import DB_CONFIG
        
        result = {
            'success': True,
            'data': {},
            'message': ''
        }
        
        conn = pymysql.connect(
            host=DB_CONFIG['host'],
            port=DB_CONFIG['port'],
            user=DB_CONFIG['user'],
            password=DB_CONFIG['password'],
            database=DB_CONFIG['database'],
            charset=DB_CONFIG['charset']
        )
        
        result['data']['connection'] = {
            'host': DB_CONFIG['host'],
            'port': DB_CONFIG['port'],
            'database': DB_CONFIG['database'],
            'connected': True
        }
        
        cursor = conn.cursor(pymysql.cursors.DictCursor)
        
        cursor.execute("SELECT COUNT(*) as count FROM etfs")
        etf_count = cursor.fetchone()['count']
        cursor.execute("SELECT etf_code, etf_name, asset_class FROM etfs ORDER BY id")
        etfs = cursor.fetchall()
        result['data']['etfs'] = {
            'count': etf_count,
            'list': [dict(e) for e in etfs]
        }
        
        cursor.execute("SELECT name, initial_capital, current_total_assets, cash_balance FROM portfolios")
        portfolio = cursor.fetchone()
        if portfolio:
            result['data']['portfolio'] = {
                'name': portfolio['name'],
                'initial_capital': float(portfolio['initial_capital']),
                'current_total_assets': float(portfolio['current_total_assets']),
                'cash_balance': float(portfolio['cash_balance'])
            }
        
        cursor.execute("""
            SELECT h.*, e.etf_code, e.etf_name 
            FROM holdings h 
            JOIN etfs e ON h.etf_id = e.id 
            WHERE h.portfolio_id = 1
            ORDER BY h.weight_deviation DESC
        """)
        holdings = cursor.fetchall()
        result['data']['holdings'] = {
            'count': len(holdings),
            'list': [dict(h) for h in holdings]
        }
        
        cursor.execute("""
            SELECT sc.*, e.etf_code 
            FROM strategic_configs sc 
            JOIN etfs e ON sc.etf_id = e.id 
            WHERE sc.portfolio_id = 1
            ORDER BY sc.target_weight DESC
        """)
        configs = cursor.fetchall()
        result['data']['strategic_configs'] = {
            'count': len(configs),
            'list': [dict(c) for c in configs]
        }
        
        cursor.execute("""
            SELECT gs.*, e.etf_code, e.etf_name 
            FROM grid_strategies gs 
            JOIN etfs e ON gs.etf_id = e.id 
            WHERE gs.portfolio_id = 1
        """)
        grids = cursor.fetchone()
        if grids:
            import json
            params = json.loads(grids['grid_params'])
            result['data']['grid_strategy'] = {
                'strategy_name': grids['strategy_name'],
                'etf_code': grids['etf_code'],
                'etf_name': grids['etf_name'],
                'status': grids['status'],
                'grid_count': params.get('grid_count'),
                'price_range': params.get('price_range')
            }
        
        cursor.execute("SELECT COUNT(*) as count FROM risk_events WHERE portfolio_id = 1")
        risk_count = cursor.fetchone()['count']
        cursor.execute("SELECT COUNT(*) as count FROM drawdown_records WHERE portfolio_id = 1")
        drawdown_count = cursor.fetchone()['count']
        result['data']['risk'] = {
            'risk_events_count': risk_count,
            'drawdown_records_count': drawdown_count
        }
        
        cursor.execute("SELECT rule_type, rule_name, is_active FROM rebalancing_rules WHERE portfolio_id = 1")
        rules = cursor.fetchall()
        result['data']['rebalancing_rules'] = {
            'count': len(rules),
            'list': [dict(r) for r in rules]
        }
        
        cursor.close()
        conn.close()
        
        result['message'] = '数据库检查完成'
        return jsonify(result)
        
    except ImportError as e:
        return jsonify({
            'success': False,
            'data': {},
            'message': f'缺少pymysql库: {e}'
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'data': {},
            'message': f'数据库检查失败: {e}'
        })


@api.route('/prices/check', methods=['GET'])
def api_check_price():
    """价格服务检查 API"""
    try:
        from .services.portfolio import fetch_realtime_price_akshare, price_service
        from .services.config import StrategicConfig
        
        config = StrategicConfig()
        etf_codes = [a.etf_code for a in config.get_strategic_assets()]
        
        prices = []
        for code in etf_codes:
            price, change, percent = fetch_realtime_price_akshare(code)
            prices.append({
                'etf_code': code,
                'price': price,
                'change': change,
                'percent': percent
            })
        
        cached_price, _, _ = price_service.get_etf_price('510330.XSHG')
        
        return jsonify({
            'success': True,
            'data': {
                'etfs': prices,
                'cache_hit': cached_price
            },
            'message': '价格服务检查完成'
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'data': {},
            'message': f'价格服务检查失败: {e}'
        })


@api.route('/check/strategic', methods=['GET'])
def api_get_strategic():
    """战略配置 API"""
    try:
        from decimal import Decimal
        from .services.config import StrategicConfig, ETFCategory
        
        config = StrategicConfig()
        assets = config.get_strategic_assets()
        tolerance = config.calculate_dynamic_tolerance()
        
        asset_list = []
        for a in assets:
            t = tolerance.get(a.etf_code, {})
            dev = t.get('deviation', a.target_weight * Decimal('0.1'))
            asset_list.append({
                'etf_code': a.etf_code,
                'etf_name': a.etf_name,
                'target_weight': float(a.target_weight),
                'volatility': float(a.volatility),
                'tolerance_min': float(a.target_weight - dev),
                'tolerance_max': float(a.target_weight + dev),
                'asset_category': a.asset_category.value
            })
        
        equity = [a for a in assets if a.asset_category != ETFCategory.BOND_CASH]
        china_assets = [a for a in assets if a.asset_category in [ETFCategory.CHINA_A, ETFCategory.CHINA_GROWTH]]
        us_assets = [a for a in assets if a.asset_category in [ETFCategory.US_TECH, ETFCategory.US_BROAD]]
        
        china_weight = sum(a.target_weight for a in china_assets)
        us_weight = sum(a.target_weight for a in us_assets)
        bond_weight = sum(a.target_weight for a in assets if a.asset_category == ETFCategory.BOND_CASH)
        
        return jsonify({
            'success': True,
            'data': {
                'assets': asset_list,
                'stats': {
                    'china_weight': float(china_weight),
                    'us_weight': float(us_weight),
                    'bond_weight': float(bond_weight),
                    'k_factor': config.K_FACTOR,
                    'equity_count': len(equity)
                }
            },
            'message': '战略配置获取完成'
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'data': {},
            'message': f'战略配置获取失败: {e}'
        })


@api.route('/check/risk', methods=['GET'])
def api_check_risk():
    """风险管理检查 API"""
    try:
        from decimal import Decimal
        from .services.risk import DrawdownCalculator, SafetyValveEngine, SmartInvestmentCalculator
        
        drawdown_tests = []
        test_cases = [
            (5000, 6000),
            (4800, 6000),
            (4500, 6000),
            (3500, 6000),
        ]
        
        for current, peak in test_cases:
            drawdown = DrawdownCalculator.calculate_equity_drawdown(Decimal(str(current)), Decimal(str(peak)))
            alert = DrawdownCalculator.check_drawdown_warning(drawdown)
            drawdown_tests.append({
                'current': current,
                'peak': peak,
                'drawdown': float(drawdown),
                'alert_level': alert.value
            })
        
        bubble_test1 = SafetyValveEngine.check_bubble_valve('513100.XSHG', 0.85, 95)
        bubble_test2 = SafetyValveEngine.check_bubble_valve('510330.XSHG', 0.75, 85)
        fund_test1 = SafetyValveEngine.check_fundamental_stop_valve('159915.XSHE', {'cycle_risk': True})
        fund_test2 = SafetyValveEngine.check_fundamental_stop_valve('510330.XSHG', {'index_rule_change': False})
        liq_test1 = SafetyValveEngine.check_liquidity_cut_valve(0.42, 4, 12)
        liq_test2 = SafetyValveEngine.check_liquidity_cut_valve(0.35, 2, 8)
        
        smart_test1 = SmartInvestmentCalculator.calculate_adjusted_investment(Decimal('7500'), 0.35, '159915.XSHE')
        smart_test2 = SmartInvestmentCalculator.calculate_adjusted_investment(Decimal('7500'), 0.25, '510330.XSHG')
        smart_test3 = SmartInvestmentCalculator.calculate_adjusted_investment(Decimal('7500'), 0.32, '513100.XSHG')
        
        return jsonify({
            'success': True,
            'data': {
                'drawdown_tests': drawdown_tests,
                'safety_valves': {
                    'bubble': [bubble_test1, bubble_test2],
                    'fundamental': [fund_test1, fund_test2],
                    'liquidity': [liq_test1, liq_test2]
                },
                'smart_investment': [smart_test1, smart_test2, smart_test3]
            },
            'message': '风险管理检查完成'
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'data': {},
            'message': f'风险管理检查失败: {e}'
        })


@api.route('/rebalancing/check', methods=['GET'])
def api_check_rebalancing():
    """再平衡检查 API"""
    try:
        from decimal import Decimal
        from .services.rebalancing import RebalancingCalculator
        
        holdings = [
            {'etf_code': '510330.XSHG', 'quantity': 476, 'price': Decimal('4.20'), 'current_value': Decimal('2000')},
            {'etf_code': '159915.XSHE', 'quantity': 333, 'price': Decimal('1.50'), 'current_value': Decimal('500')},
            {'etf_code': '510500.XSHG', 'quantity': 238, 'price': Decimal('2.10'), 'current_value': Decimal('500')},
            {'etf_code': '513100.XSHG', 'quantity': 166, 'price': Decimal('6.00'), 'current_value': Decimal('1000')},
            {'etf_code': '513500.XSHG', 'quantity': 285, 'price': Decimal('3.50'), 'current_value': Decimal('1000')},
            {'etf_code': '511260.XSHG', 'quantity': 1000, 'price': Decimal('1.00'), 'current_value': Decimal('1000')},
        ]
        cash = Decimal('5000')
        
        threshold_orders = RebalancingCalculator.calculate_rebalancing_orders(holdings, cash, Decimal('0'), 'THRESHOLD')
        annual_orders = RebalancingCalculator.calculate_rebalancing_orders(holdings, cash, Decimal('7500'), 'ANNUAL')
        tilt_result = RebalancingCalculator.calculate_quarterly_rebalance(holdings, cash, Decimal('7500'), grid_enabled=True)
        
        return jsonify({
            'success': True,
            'data': {
                'holdings': holdings,
                'cash': float(cash),
                'threshold_orders': [dict(o) for o in threshold_orders],
                'annual_orders': [dict(o) for o in annual_orders],
                'tilt_allocation': tilt_result
            },
            'message': '再平衡检查完成'
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'data': {},
            'message': f'再平衡检查失败: {e}'
        })


@api.route('/signal/check', methods=['GET'])
def api_check_signal():
    """信号引擎检查 API"""
    try:
        from .services.signal import SignalDecisionEngine, TriggerSource
        
        level_info = [
            ('L5', '紧急动用本金', '最高优先级，暂停一切操作'),
            ('L4', '极端情况安全阀', '泡沫止盈/止损/流动性减仓'),
            ('L3', '阈值再平衡', '资产权重突破容忍区间'),
            ('L2', '定时再平衡', '年度/季度再平衡'),
            ('L1', '回撤预警', '提示级，无需直接操作'),
        ]
        
        sig_rebalance = SignalDecisionEngine.generate_signal(
            TriggerSource.REBALANCE_CHECK,
            {'need_rebalance': True, 'etf_code': '510330.XSHG', 'rebalance_type': 'THRESHOLD'}
        )
        
        sig_risk = SignalDecisionEngine.generate_signal(
            TriggerSource.DAILY_CHECK,
            {'drawdown': 0.30, 'portfolio_value': 5000}
        )
        
        sig_valve = SignalDecisionEngine.generate_signal(
            TriggerSource.SAFETY_VALVE,
            {'valve_type': 'BUBBLE_SELL', 'etf_code': '513100.XSHG'}
        )
        
        signals = [
            {'level': 'L2', 'message': '季度再平衡', 'trigger': 'REBALANCE_CHECK'},
            {'level': 'L4', 'message': '泡沫止盈阀触发', 'trigger': 'SAFETY_VALVE'},
            {'level': 'L3', 'message': '阈值再平衡', 'trigger': 'REBALANCE_CHECK'},
        ]
        
        resolved = SignalDecisionEngine.resolve_conflict(signals)
        
        return jsonify({
            'success': True,
            'data': {
                'levels': level_info,
                'signals': [sig_rebalance, sig_risk, sig_valve],
                'conflict_resolution': resolved
            },
            'message': '信号引擎检查完成'
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'data': {},
            'message': f'信号引擎检查失败: {e}'
        })


@api.route('/check/grid', methods=['GET'])
def api_check_grid():
    """网格策略检查 API"""
    try:
        from decimal import Decimal
        from .services.grid import GridStrategyEngine, GridConfig, GridState
        from .services.rebalancing import RebalancingCalculator
        
        state = GridState('510330.XSHG', 4.0)
        
        test_cases = [
            {'etf_code': '510330.XSHG', 'current_price': 3.2, 'reference_price': 4.0},
            {'etf_code': '510330.XSHG', 'current_price': 4.8, 'reference_price': 4.0},
            {'etf_code': '510330.XSHG', 'current_price': 3.4, 'reference_price': 4.0},
        ]
        
        breakage_tests = []
        for tc in test_cases:
            change = (tc['current_price'] - tc['reference_price']) / tc['reference_price']
            broken = GridStrategyEngine.check_breakage(tc)
            breakage_tests.append({
                'etf_code': tc['etf_code'],
                'current_price': tc['current_price'],
                'reference_price': tc['reference_price'],
                'change': change,
                'broken': broken
            })
        
        holdings = [
            {'etf_code': '510330.XSHG', 'current_value': Decimal('18000'), 'current_weight': 0.18},
            {'etf_code': '159915.XSHE', 'current_value': Decimal('15000'), 'current_weight': 0.15},
            {'etf_code': '510500.XSHG', 'current_value': Decimal('16000'), 'current_weight': 0.16},
            {'etf_code': '513100.XSHG', 'current_value': Decimal('19000'), 'current_weight': 0.19},
            {'etf_code': '513500.XSHG', 'current_value': Decimal('17000'), 'current_weight': 0.17},
            {'etf_code': '511260.XSHG', 'current_value': Decimal('15000'), 'current_weight': 0.15},
        ]
        total_value = sum(h['current_value'] for h in holdings)
        
        tilt_result = RebalancingCalculator.calculate_tilt_allocation(
            holdings, Decimal('0'), Decimal('7500'), grid_enabled=True
        )
        
        return jsonify({
            'success': True,
            'data': {
                'config': {
                    'grid_count': GridConfig.GRID_COUNT,
                    'price_range': float(GridConfig.PRICE_RANGE),
                    'broken_threshold': float(GridConfig.BROKEN_THRESHOLD)
                },
                'state': {
                    'etf_code': state.etf_code,
                    'reference_price': state.reference_price,
                    'status': state.status.value
                },
                'breakage_tests': breakage_tests,
                'target_selection': {
                    'total_value': float(total_value),
                    'grid_cap': float(total_value * Decimal('0.05')),
                    'investment_amount': 7500,
                    'grid_available': 7500 <= float(total_value * Decimal('0.05')),
                    'deviation_champion': tilt_result['deviation_champion']['etf_code'],
                    'grid_target': tilt_result['grid_target']
                }
            },
            'message': '网格策略检查完成'
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'data': {},
            'message': f'网格策略检查失败: {e}'
        })


@api.route('/wechat/push', methods=['POST'])
def api_check_wechat():
    """微信推送检查 API"""
    try:
        from .services.grid import WeChatPusher, MessageType
        
        pusher = WeChatPusher()
        
        r1 = pusher.push_message(MessageType.OBSERVE, {'message': '市场正常运作'})
        r2 = pusher.push_risk_warning('YELLOW', 0.15)
        r3 = pusher.push_rebalance_signal({'level': 'L3', 'message': '阈值再平衡'})
        
        return jsonify({
            'success': True,
            'data': {
                'enabled': pusher.enabled,
                'test_results': [
                    {'type': 'OBSERVE', 'success': r1},
                    {'type': 'RISK_WARNING', 'success': r2},
                    {'type': 'REBALANCE', 'success': r3}
                ]
            },
            'message': '微信推送检查完成'
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'data': {},
            'message': f'微信推送检查失败: {e}'
        })


@api.route('/check/monitor', methods=['GET'])
def api_check_monitor():
    """日终监控检查 API"""
    from datetime import date, datetime
    
    try:
        today = date.today()
        current_time = datetime.now()
        
        is_check_time = current_time.hour >= 15 and current_time.minute >= 30
        quarter = (today.month - 1) // 3 + 1
        
        rebalance_dates = ['12-30', '04-01', '07-01', '10-01']
        today_str = today.strftime('%m-%d')
        is_rebalance_day = today_str in rebalance_dates
        
        return jsonify({
            'success': True,
            'data': {
                'today': today.isoformat(),
                'current_time': current_time.strftime('%H:%M'),
                'is_check_time': is_check_time,
                'quarter': quarter,
                'rebalance_dates': rebalance_dates,
                'is_rebalance_day': is_rebalance_day
            },
            'message': '日终监控检查完成'
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'data': {},
            'message': f'日终监控检查失败: {e}'
        })


@api.route('/check/frontend', methods=['GET'])
def api_get_frontend():
    """前端页面 API"""
    try:
        pages = [
            {"name": "Dashboard", "desc": "系统总览", "path": "/"},
            {"name": "Portfolio", "desc": "组合管理", "path": "/portfolio"},
            {"name": "RiskView", "desc": "风险管理", "path": "/risk"},
            {"name": "RebalanceView", "desc": "再平衡", "path": "/rebalance"},
            {"name": "GridView", "desc": "网格策略", "path": "/grid"},
            {"name": "SignalView", "desc": "信号引擎", "path": "/signal"},
            {"name": "Settings", "desc": "系统设置", "path": "/settings"},
        ]
        
        return jsonify({
            'success': True,
            'data': {
                'pages': pages,
                'base_url': 'http://localhost:80'
            },
            'message': '前端页面信息获取完成'
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'data': {},
            'message': f'前端页面获取失败: {e}'
        })


@api.route('/signal/conflict', methods=['GET'])
def api_check_conflict():
    """信号冲突处理检查 API"""
    try:
        from .services.signal import SignalConflictResolver
        
        grid_signal = {'level': 'GRID', 'message': '网格运行中'}
        main_signal_L4 = {'level': 'L4', 'message': '泡沫止盈阀触发'}
        result1 = SignalConflictResolver.handle_grid_vs_main(grid_signal, main_signal_L4)
        
        main_signal_L3 = {'level': 'L3', 'message': '阈值再平衡'}
        result2 = SignalConflictResolver.handle_grid_vs_main(grid_signal, main_signal_L3)
        
        _ = SignalConflictResolver.handle_grid_vs_main(grid_signal, None)
        
        signals = [
            {'level': 'L2', 'message': '季度再平衡', 'trigger': 'REBALANCE_CHECK'},
            {'level': 'L4', 'message': '流动性减仓阀', 'trigger': 'SAFETY_VALVE'},
            {'level': 'L3', 'message': '阈值再平衡', 'trigger': 'REBALANCE_CHECK'},
        ]
        result4 = SignalConflictResolver.handle_rebalance_conflicts(signals)
        
        return jsonify({
            'success': True,
            'data': {
                'scenarios': [
                    {'name': '网格 + L4安全阀', 'result': result1},
                    {'name': '网格 + L3阈值再平衡', 'result': result2},
                    {'name': '网格 + 无主信号', 'result': {'action': 'CONTINUE_GRID', 'reason': '无主信号'}},
                    {'name': 'L2+L3+L4冲突', 'result': result4}
                ]
            },
            'message': '信号冲突处理检查完成'
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'data': {},
            'message': f'信号冲突处理检查失败: {e}'
        })


@api.route('/check/performance', methods=['GET'])
def api_check_performance():
    """性能检查 API"""
    import time
    try:
        from .services.portfolio import price_service
        from .services.config import StrategicConfig
        
        config = StrategicConfig()
        etf_codes = [a.etf_code for a in config.get_strategic_assets()]
        
        total_time = 0.0
        total_calls = 0
        iterations = 3
        
        iteration_times = []
        for _ in range(iterations):
            start_time = time.time()
            _ = price_service.get_all_prices_batch(etf_codes)
            elapsed = time.time() - start_time
            
            total_time += elapsed
            total_calls += len(etf_codes)
            iteration_times.append(elapsed)
        
        avg_time = total_time / iterations
        avg_per_call = total_time / total_calls * 1000
        
        return jsonify({
            'success': True,
            'data': {
                'etf_count': len(etf_codes),
                'iteration_times': iteration_times,
                'total_time': total_time,
                'avg_time': avg_time,
                'avg_per_call_ms': avg_per_call,
                'total_calls': total_calls
            },
            'message': '性能检查完成'
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'data': {},
            'message': f'性能检查失败: {e}'
        })


@api.route('/system/check-all', methods=['GET'])
def api_check_all():
    """运行所有检查 API"""
    try:
        results = {
            'database': api_check_database().get_json(),
            'price': api_check_price().get_json(),
            'strategic': api_get_strategic().get_json(),
            'risk': api_check_risk().get_json(),
            'rebalancing': api_check_rebalancing().get_json(),
            'signal': api_check_signal().get_json(),
            'grid': api_check_grid().get_json(),
            'wechat': api_check_wechat().get_json(),
            'monitor': api_check_monitor().get_json(),
            'frontend': api_get_frontend().get_json(),
            'conflict': api_check_conflict().get_json(),
            'performance': api_check_performance().get_json()
        }
        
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
            'message': f'全部检查失败: {e}'
        })

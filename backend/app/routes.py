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


# ========== 检查器 API ==========

@api.route('/check/database', methods=['GET'])
def api_check_database():
    """数据库检查 API"""
    from app.checkers import check_database
    result = check_database()
    return jsonify(result)


@api.route('/check/price', methods=['GET'])
def api_check_price():
    """价格服务检查 API"""
    from app.checkers import check_price
    result = check_price()
    return jsonify(result)


@api.route('/check/strategic', methods=['GET'])
def api_get_strategic():
    """战略配置 API"""
    from app.checkers import get_strategic
    result = get_strategic()
    return jsonify(result)


@api.route('/check/risk', methods=['GET'])
def api_check_risk():
    """风险管理检查 API"""
    from app.checkers import check_risk
    result = check_risk()
    return jsonify(result)


@api.route('/check/rebalancing', methods=['GET'])
def api_check_rebalancing():
    """再平衡检查 API"""
    from app.checkers import check_rebalancing
    result = check_rebalancing()
    return jsonify(result)


@api.route('/check/signal', methods=['GET'])
def api_check_signal():
    """信号引擎检查 API"""
    from app.checkers import check_signal
    result = check_signal()
    return jsonify(result)


@api.route('/check/grid', methods=['GET'])
def api_check_grid():
    """网格策略检查 API"""
    from app.checkers import check_grid
    result = check_grid()
    return jsonify(result)


@api.route('/check/wechat', methods=['GET'])
def api_check_wechat():
    """微信推送检查 API"""
    from app.checkers import check_wechat
    result = check_wechat()
    return jsonify(result)


@api.route('/check/monitor', methods=['GET'])
def api_check_monitor():
    """日终监控检查 API"""
    from app.checkers import check_monitor
    result = check_monitor()
    return jsonify(result)


@api.route('/check/frontend', methods=['GET'])
def api_get_frontend():
    """前端页面 API"""
    from app.checkers import get_frontend
    result = get_frontend()
    return jsonify(result)


@api.route('/check/conflict', methods=['GET'])
def api_check_conflict():
    """信号冲突处理检查 API"""
    from app.checkers import check_conflict
    result = check_conflict()
    return jsonify(result)


@api.route('/check/performance', methods=['GET'])
def api_check_performance():
    """性能检查 API"""
    from app.checkers import check_performance
    result = check_performance()
    return jsonify(result)


@api.route('/check/all', methods=['GET'])
def api_check_all():
    """运行所有检查 API"""
    from app.checkers import (
        check_database, check_price, get_strategic, check_risk, check_rebalancing,
        check_signal, check_grid, check_wechat, check_monitor, get_frontend,
        check_conflict, check_performance
    )
    
    results = {
        'database': check_database(),
        'price': check_price(),
        'strategic': get_strategic(),
        'risk': check_risk(),
        'rebalancing': check_rebalancing(),
        'signal': check_signal(),
        'grid': check_grid(),
        'wechat': check_wechat(),
        'monitor': check_monitor(),
        'frontend': get_frontend(),
        'conflict': check_conflict(),
        'performance': check_performance()
    }
    
    all_success = all(r.get('success', False) for r in results.values())
    
    return jsonify({
        'success': all_success,
        'data': results,
        'message': '所有检查完成'
    })

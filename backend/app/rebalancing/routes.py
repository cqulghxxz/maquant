from flask import jsonify, request
import logging
from app.auth.manager import login_required
from .engine import RebalancingEngine

logger = logging.getLogger(__name__)

def init_rebalancing_routes(app):
    """初始化再平衡路由"""
    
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
            
            plan = engine.generate_rebalance_plan(
                check_result['deviations'], 
                check_result['total_value']
            )
            
            return jsonify(plan)
            
        except Exception as e:
            logger.error(f"生成再平衡计划失败: {e}")
            return jsonify({'error': str(e)}), 500
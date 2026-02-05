from flask import Blueprint, jsonify, request
from services.database import db
from models.portfolio import Portfolio, Holding, AssetConfig
from models.trade import TradeRecord
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)

api_bp = Blueprint('api', __name__, url_prefix='/api')

# 资产配置API
@api_bp.route('/asset-configs', methods=['GET'])
def get_asset_configs():
    """获取战略资产配置"""
    try:
        configs = AssetConfig.query.all()
        return jsonify({
            'success': True,
            'data': [{
                'code': config.code,
                'name': config.name,
                'targetWeight': config.target_weight,
                'minWeight': config.min_weight,
                'maxWeight': config.max_weight,
                'category': config.category,
                'description': config.description
            } for config in configs]
        })
    except Exception as e:
        logger.error(f"获取资产配置失败: {e}")
        return jsonify({'success': False, 'message': '获取资产配置失败'}), 500

# 持仓信息API
@api_bp.route('/holdings', methods=['GET'])
def get_holdings():
    """获取当前持仓信息"""
    try:
        portfolio = Portfolio.query.first()
        if not portfolio:
            return jsonify({'success': False, 'message': '投资组合不存在'}), 404
            
        holdings = Holding.query.filter_by(portfolio_id=portfolio.id).all()
        
        # 计算总资产
        total_market_value = sum(h.market_value for h in holdings)
        
        holdings_data = []
        for holding in holdings:
            config = AssetConfig.query.filter_by(code=holding.code).first()
            if config:
                current_weight = holding.market_value / total_market_value if total_market_value > 0 else 0
                deviation = (current_weight - config.target_weight) * 100
                
                holdings_data.append({
                    'code': holding.code,
                    'name': config.name,
                    'currentWeight': current_weight,
                    'targetWeight': config.target_weight,
                    'deviation': deviation,
                    'marketValue': holding.market_value,
                    'quantity': holding.quantity,
                    'price': holding.price,
                    'isOutOfRange': (current_weight < config.min_weight or 
                                   current_weight > config.max_weight)
                })
        
        return jsonify({
            'success': True,
            'data': holdings_data
        })
    except Exception as e:
        logger.error(f"获取持仓信息失败: {e}")
        return jsonify({'success': False, 'message': '获取持仓信息失败'}), 500

# 投资组合状态API
@api_bp.route('/portfolio-status', methods=['GET'])
def get_portfolio_status():
    """获取投资组合状态"""
    try:
        portfolio = Portfolio.query.first()
        if not portfolio:
            return jsonify({'success': False, 'message': '投资组合不存在'}), 404
        
        # 计算下次再平衡日期（季度再平衡）
        today = datetime.now()
        next_rebalance = get_next_rebalance_date(today)
        
        # 判断再平衡类型
        rebalance_type = get_rebalance_type(today)
        
        return jsonify({
            'success': True,
            'data': {
                'totalAssets': portfolio.total_assets,
                'cashBalance': portfolio.cash_balance,
                'investmentAmount': portfolio.investment_amount,
                'nextRebalanceDate': next_rebalance.strftime('%Y-%m-%d'),
                'rebalanceType': rebalance_type
            }
        })
    except Exception as e:
        logger.error(f"获取组合状态失败: {e}")
        return jsonify({'success': False, 'message': '获取组合状态失败'}), 500

# 网格策略API
@api_bp.route('/grid-strategy', methods=['GET'])
def get_grid_strategy():
    """获取网格策略信息"""
    try:
        # 这里应该从数据库获取网格策略数据
        # 暂时返回模拟数据
        return jsonify({
            'success': True,
            'data': {
                'targetETF': '159915.XSHE',
                'gridLevels': 7,
                'priceRange': 15,
                'perGridAmount': 1500,
                'currentGrid': 3,
                'status': 'running',
                'startDate': '2024-01-01',
                'totalProfit': 2450.50
            }
        })
    except Exception as e:
        logger.error(f"获取网格策略失败: {e}")
        return jsonify({'success': False, 'message': '获取网格策略失败'}), 500

# 再平衡操作API
@api_bp.route('/rebalance', methods=['POST'])
def execute_rebalance():
    """执行再平衡计算"""
    try:
        data = request.get_json()
        rebalance_type = data.get('type', 'quarterly')
        
        # 根据再平衡类型计算操作清单
        operations = calculate_rebalance_operations(rebalance_type)
        
        return jsonify({
            'success': True,
            'data': operations
        })
    except Exception as e:
        logger.error(f"再平衡计算失败: {e}")
        return jsonify({'success': False, 'message': '再平衡计算失败'}), 500

# 交易历史API
@api_bp.route('/trade-history', methods=['GET'])
def get_trade_history():
    """获取交易历史"""
    try:
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        
        trades = TradeRecord.query.order_by(TradeRecord.date.desc()).paginate(
            page=page, per_page=per_page, error_out=False
        )
        
        return jsonify({
            'success': True,
            'data': [{
                'id': trade.id,
                'date': trade.date.strftime('%Y-%m-%d'),
                'code': trade.code,
                'name': trade.name,
                'operation': trade.operation,
                'quantity': trade.quantity,
                'price': trade.price,
                'amount': trade.amount,
                'type': trade.trade_type
            } for trade in trades.items],
            'total': trades.total,
            'page': page,
            'per_page': per_page
        })
    except Exception as e:
        logger.error(f"获取交易历史失败: {e}")
        return jsonify({'success': False, 'message': '获取交易历史失败'}), 500

def get_next_rebalance_date(today):
    """计算下次再平衡日期"""
    # 季度再平衡日期：4月1日、7月1日、10月1日、12月30日
    quarterly_dates = [
        datetime(today.year, 4, 1),
        datetime(today.year, 7, 1), 
        datetime(today.year, 10, 1),
        datetime(today.year, 12, 30)
    ]
    
    # 找到下一个再平衡日期
    for date in quarterly_dates:
        if date > today:
            return date
    
    # 如果今年已过所有日期，返回明年第一个日期
    return datetime(today.year + 1, 4, 1)

def get_rebalance_type(today):
    """判断再平衡类型"""
    if today.month == 12 and today.day == 30:
        return 'annual'
    elif today.month in [4, 7, 10] and today.day == 1:
        return 'quarterly'
    else:
        return 'threshold'

def calculate_rebalance_operations(rebalance_type):
    """计算再平衡操作清单"""
    # 这里应该实现实际的再平衡算法
    # 暂时返回模拟数据
    return [
        {
            'code': '510330.XSHG',
            'name': '沪深300ETF',
            'operation': 'buy',
            'amount': 7500,
            'quantity': 1948,
            'currentWeight': 0.28,
            'targetWeight': 0.30,
            'deviation': -2.0
        },
        {
            'code': '159915.XSHE',
            'name': '创业板ETF',
            'operation': 'sell',
            'amount': 2500,
            'quantity': 1020,
            'currentWeight': 0.22,
            'targetWeight': 0.20,
            'deviation': 2.0
        }
    ]
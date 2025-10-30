from flask import jsonify
import logging
from datetime import datetime, timezone
from app.auth.manager import login_required
from services.database import get_db_connection
from .calculator import calculate_portfolio_metrics
from .price_service import update_realtime_prices

logger = logging.getLogger(__name__)

def init_portfolio_routes(app):
    """初始化投资组合路由"""
    
    @app.route('/api/portfolios/<int:portfolio_id>', methods=['GET'])
    @login_required
    def get_portfolio(portfolio_id):
        """获取投资组合数据"""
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
            
            # 获取持仓信息
            holdings = get_portfolio_holdings(cursor, portfolio_id)
            
            # 查询现金余额
            cash_balance = get_cash_balance(cursor, portfolio_id)

            # 计算汇总信息
            summary = calculate_portfolio_summary(holdings, cash_balance, portfolio)
            
            cursor.close()
            connection.close()
            
            return jsonify({
                'portfolio': portfolio,
                'holdings': holdings,
                'summary': summary
            })
            
        except Exception as e:
            logger.error(f"获取投资组合数据失败: {e}")
            return jsonify({'error': str(e)}), 500

    @app.route('/api/portfolios/calculate-weights', methods=['POST'])
    @login_required
    def calculate_weights():
        """计算权重"""
        try:
            connection = get_db_connection()
            if not connection:
                return jsonify({'error': '数据库连接失败'}), 500
            
            cursor = connection.cursor()
            
            total_value = calculate_total_portfolio_value(cursor)
            
            # 更新每个持仓的权重
            update_holdings_weights(cursor, total_value)
            
            connection.commit()
            cursor.close()
            connection.close()
            
            return jsonify({'success': True, 'message': '权重计算完成'})
            
        except Exception as e:
            logger.error(f"权重计算失败: {e}")
            return jsonify({'error': str(e)}), 500

    @app.route('/api/portfolios/etfs', methods=['GET'])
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

    @app.route('/api/portfolios/prices/update-realtime', methods=['POST'])
    @login_required
    def api_update_realtime_prices():
        """手动触发实时价格更新"""
        success = update_realtime_prices()
        return jsonify({
            'success': success,
            'message': '实时价格更新完成' if success else '实时价格更新失败',
            'timestamp': datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S')
        })

    @app.route('/api/portfolios/<int:portfolio_id>/refresh-metrics', methods=['POST'])
    @login_required
    def api_refresh_portfolio_metrics(portfolio_id):
        """手动刷新组合指标"""
        success = calculate_portfolio_metrics(portfolio_id)
        return jsonify({
            'success': success,
            'message': f'组合{portfolio_id}指标刷新完成' if success else f'组合{portfolio_id}指标刷新失败',
            'timestamp': datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S')
        })

# 辅助函数
def get_portfolio_holdings(cursor, portfolio_id):
    """获取投资组合持仓"""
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
    return cursor.fetchall()

def get_cash_balance(cursor, portfolio_id):
    """获取现金余额"""
    cursor.execute("SELECT total_balance FROM cash_accounts WHERE portfolio_id = %s", (portfolio_id,))
    cash_account = cursor.fetchone()
    return cash_account['total_balance'] if cash_account else 0

def calculate_portfolio_summary(holdings, cash_balance, portfolio):
    """计算投资组合汇总信息"""
    stock_value = sum([h['market_value'] or 0 for h in holdings])
    total_value = stock_value + cash_balance
    total_holdings = len(holdings)
    total_pnl = total_value - portfolio['initial_capital']
    total_pnl_percent = (total_pnl / portfolio['initial_capital'] * 100) if portfolio['initial_capital'] > 0 else 0
    
    return {
        'total_value': total_value,
        'total_holdings': total_holdings,
        'total_unrealized_pnl': total_pnl,
        'total_return_percent': total_pnl_percent,
        'last_updated': datetime.now(timezone.utc).isoformat()
    }

def calculate_total_portfolio_value(cursor):
    """计算投资组合总价值"""
    cursor.execute("SELECT SUM(market_value) as total_value FROM portfolio_holdings WHERE portfolio_id = 1")
    stock_result = cursor.fetchone()
    stock_value = stock_result[0] if stock_result[0] else 0
    
    cursor.execute("SELECT total_balance FROM cash_accounts WHERE portfolio_id = 1")
    cash_result = cursor.fetchone()
    cash_balance = cash_result[0] if cash_result else 0
    
    return stock_value + cash_balance

def update_holdings_weights(cursor, total_value):
    """更新持仓权重"""
    cursor.execute("SELECT id, market_value FROM portfolio_holdings WHERE portfolio_id = 1")
    holdings = cursor.fetchall()
    
    for holding_id, market_value in holdings:
        weight = (market_value / total_value) if total_value > 0 else 0
        cursor.execute("UPDATE portfolio_holdings SET current_weight = %s WHERE id = %s", (weight, holding_id))
# app/portfolio/calculator.py
import logging
from datetime import datetime, timezone
from services.database import get_db_connection

logger = logging.getLogger(__name__)

class PortfolioCalculator:
    """投资组合计算 - 扩展现有类"""
    
    def __init__(self):
        pass
    
    def calculate_all_portfolio_metrics(self):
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
                self.calculate_portfolio_metrics(portfolio_id)
            
            return True
            
        except Exception as e:
            logger.error(f"计算组合指标失败: {str(e)}")
            return False

    def calculate_portfolio_metrics(self, portfolio_id):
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
            current_time = datetime.now(timezone.utc)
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
                        current_time,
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

# 全局实例
portfolio_calculator = PortfolioCalculator()

# 兼容性函数
def calculate_all_portfolio_metrics():
    """计算所有投资组合的持仓指标 - 兼容性包装"""
    return portfolio_calculator.calculate_all_portfolio_metrics()

def calculate_portfolio_metrics(portfolio_id):
    """计算指定投资组合的持仓指标 - 兼容性包装"""
    return portfolio_calculator.calculate_portfolio_metrics(portfolio_id)
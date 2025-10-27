import mysql.connector
import os
from datetime import datetime

class WeightCalculator:
    """权重计算引擎"""
    
    def __init__(self):
        self.db_config = {
            'host': os.getenv('DB_HOST', 'mysql'),
            'user': os.getenv('DB_USER', 'maquant'),
            'password': os.getenv('DB_PASSWORD', 'maquant@lgh740729'),
            'database': os.getenv('DB_NAME', 'maquant'),
            'charset': 'utf8mb4'
        }
    
    def get_db_connection(self):
        """获取数据库连接"""
        try:
            return mysql.connector.connect(**self.db_config)
        except Exception as e:
            print(f"数据库连接失败: {e}")
            return None
    
    def calculate_portfolio_weights(self, portfolio_id=1):
        """计算投资组合权重"""
        try:
            conn = self.get_db_connection()
            if not conn:
                return None
            
            cursor = conn.cursor(dictionary=True)
            
            # 获取ETF当前价格（这里先用成本价模拟，后续集成实时行情）
            etf_prices = {
                '510330.XSHG': 3.50,   # 沪深300ETF模拟价格
                '159915.XSHE': 1.65,   # 创业板ETF模拟价格  
                '510500.XSHG': 5.60,   # 中证500ETF模拟价格
                '513100.XSHG': 12.50,  # 纳指ETF模拟价格
                '159920.XSHE': 1.20,   # 恒生ETF模拟价格
                '511260.XSHG': 101.20  # 国债ETF模拟价格
            }
            
            # 获取持仓数据
            cursor.execute("""
                SELECT ph.id, se.etf_code, se.etf_name, ph.quantity, ph.avg_cost
                FROM portfolio_holdings ph
                JOIN strategic_etfs se ON ph.etf_id = se.id
                WHERE ph.portfolio_id = %s
            """, (portfolio_id,))
            holdings = cursor.fetchall()
            
            # 计算市值和权重
            total_value = 0
            updated_holdings = []
            
            for holding in holdings:
                etf_code = holding['etf_code']
                current_price = etf_prices.get(etf_code, holding['avg_cost'])
                market_value = holding['quantity'] * current_price
                total_value += market_value
                
                updated_holdings.append({
                    'id': holding['id'],
                    'etf_code': etf_code,
                    'etf_name': holding['etf_name'],
                    'quantity': holding['quantity'],
                    'avg_cost': holding['avg_cost'],
                    'current_price': current_price,
                    'market_value': market_value
                })
            
            # 计算权重并更新数据库
            for holding in updated_holdings:
                current_weight = holding['market_value'] / total_value if total_value > 0 else 0
                
                # 更新数据库
                cursor.execute("""
                    UPDATE portfolio_holdings 
                    SET market_value = %s, current_weight = %s, updated_at = %s
                    WHERE id = %s
                """, (holding['market_value'], current_weight, datetime.now(), holding['id']))
            
            # 更新投资组合总价值
            cursor.execute("""
                UPDATE strategic_portfolios 
                SET current_value = %s, updated_at = %s
                WHERE id = %s
            """, (total_value, datetime.now(), portfolio_id))
            
            conn.commit()
            cursor.close()
            conn.close()
            
            return {
                'total_value': total_value,
                'holdings': updated_holdings,
                'timestamp': datetime.now().isoformat()
            }
            
        except Exception as e:
            print(f"权重计算失败: {e}")
            if conn:
                conn.rollback()
                cursor.close()
                conn.close()
            return None

# 测试权重计算
if __name__ == '__main__':
    calculator = WeightCalculator()
    result = calculator.calculate_portfolio_weights()
    if result:
        print(f"总资产: ¥{result['total_value']:,.2f}")
        for holding in result['holdings']:
            weight = (holding['market_value'] / result['total_value']) * 100
            print(f"{holding['etf_code']}: {weight:.2f}%")

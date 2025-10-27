import mysql.connector
import os
import logging
from datetime import datetime, timedelta
from decimal import Decimal
from typing import Dict, List, Optional

logger = logging.getLogger(__name__)

class RebalancingEngine:
    """再平衡引擎 - 修复版本"""
    
    # 投资宪法配置（与前端保持一致）
    TARGET_WEIGHTS = {
        '510330.XSHG': Decimal('0.30'),
        '159915.XSHE': Decimal('0.20'),
        '510500.XSHG': Decimal('0.15'),
        '513100.XSHG': Decimal('0.15'),
        '159920.XSHE': Decimal('0.10'),
        '511260.XSHG': Decimal('0.10')
    }
    
    TOLERANCE_RANGES = {
        '510330.XSHG': {'min': Decimal('0.25'), 'max': Decimal('0.35')},
        '159915.XSHE': {'min': Decimal('0.14'), 'max': Decimal('0.26')},
        '510500.XSHG': {'min': Decimal('0.10'), 'max': Decimal('0.20')},
        '513100.XSHG': {'min': Decimal('0.09'), 'max': Decimal('0.21')},
        '159920.XSHE': {'min': Decimal('0.05'), 'max': Decimal('0.15')},
        '511260.XSHG': {'min': Decimal('0.07'), 'max': Decimal('0.13')}
    }
    
    def __init__(self):
        self.db_config = {
            'host': os.getenv('MYSQL_HOST', 'maquant-mysql'),
            'user': os.getenv('MYSQL_USER', 'maquant'),
            'password': os.getenv('MYSQL_PASSWORD', 'maquant@lgh740729'),
            'database': os.getenv('MYSQL_DATABASE', 'maquant'),
            'charset': 'utf8mb4'
        }
    
    def get_db_connection(self):
        """获取数据库连接"""
        try:
            return mysql.connector.connect(**self.db_config)
        except Exception as e:
            logger.error(f"数据库连接失败: {e}")
            return None
    
    def check_rebalance_conditions(self, portfolio_id=1) -> Dict:
        """检查再平衡条件"""
        try:
            conn = self.get_db_connection()
            if not conn:
                return {'needs_rebalance': False, 'deviations': []}
            
            cursor = conn.cursor(dictionary=True)
            
            # 获取当前持仓和权重
            cursor.execute("""
                SELECT 
                    se.etf_code,
                    se.etf_name,
                    ph.current_weight,
                    se.target_weight,
                    se.tolerance_lower,
                    se.tolerance_upper,
                    ph.market_value,
                    (SELECT SUM(market_value) FROM portfolio_holdings WHERE portfolio_id = %s) as total_value
                FROM portfolio_holdings ph
                JOIN strategic_etfs se ON ph.etf_id = se.id
                WHERE ph.portfolio_id = %s
            """, (portfolio_id, portfolio_id))
            
            holdings = cursor.fetchall()
            cursor.close()
            conn.close()
            
            deviations = []
            needs_rebalance = False
            
            for holding in holdings:
                etf_code = holding['etf_code']
                current_weight = Decimal(str(holding['current_weight']))
                target_weight = Decimal(str(holding['target_weight']))
                tolerance_lower = Decimal(str(holding['tolerance_lower']))
                tolerance_upper = Decimal(str(holding['tolerance_upper']))
                
                # 检查是否突破容忍区间
                if current_weight < tolerance_lower or current_weight > tolerance_upper:
                    deviation = {
                        'etf_code': etf_code,
                        'etf_name': holding['etf_name'],
                        'current_weight': float(current_weight),
                        'target_weight': float(target_weight),
                        'tolerance_lower': float(tolerance_lower),
                        'tolerance_upper': float(tolerance_upper),
                        'deviation': float(current_weight - target_weight),
                        'market_value': float(holding['market_value']),
                        'reason': self._format_deviation_reason(etf_code, current_weight, target_weight)
                    }
                    deviations.append(deviation)
                    needs_rebalance = True
            
            return {
                'needs_rebalance': needs_rebalance,
                'deviations': deviations,
                'total_value': float(holdings[0]['total_value']) if holdings else 0,
                'check_time': datetime.now().isoformat()
            }
            
        except Exception as e:
            logger.error(f"检查再平衡条件失败: {e}")
            return {'needs_rebalance': False, 'deviations': [], 'error': str(e)}
    
    def generate_rebalance_plan(self, deviations, total_value, cash_available=0):
        """生成再平衡操作计划 - 修复版本"""
        try:
            from datetime import datetime, timedelta
            
            plan = {
                'trigger_type': 'THRESHOLD',
                'actions': [],
                'total_value': total_value,
                'cash_available': cash_available,
                'total_adjustment': 0,
                'execution_deadline': (datetime.now() + timedelta(days=2)).isoformat(),
                'created_at': datetime.now().isoformat(),
                'message': '再平衡计划生成完成'
            }
            
            # 如果有偏离的ETF，生成调整建议
            if deviations:
                for deviation_info in deviations:
                    etf_code = deviation_info.get('etf_code')
                    current_weight = deviation_info.get('current_weight', 0)
                    target_weight = deviation_info.get('target_weight', 0)
                    
                    # 正确计算调整金额：目标权重 - 当前权重
                    adjustment_amount = total_value * (target_weight - current_weight)
                    
                    # 只有金额超过100元才执行调整
                    if abs(adjustment_amount) > 100:
                        # 使用真实价格估算（这里需要从数据库获取实时价格）
                        current_price = self._get_etf_current_price(etf_code)
                        if not current_price:
                            current_price = 100.0  # 默认值
                        
                        # 计算股数并确保最小交易单位
                        shares = self._calculate_shares(abs(adjustment_amount), current_price, etf_code)
                        
                        action = {
                            'etf_code': etf_code,
                            'action_type': 'BUY' if adjustment_amount > 0 else 'SELL',
                            'planned_amount': abs(adjustment_amount),
                            'shares': shares,
                            'current_price': current_price,
                            'current_weight': current_weight,
                            'target_weight': target_weight,
                            'reason': deviation_info.get('reason', '权重偏离调整')
                        }
                        plan['actions'].append(action)
                        plan['total_adjustment'] += abs(adjustment_amount)
            
            logger.info(f"生成再平衡计划: {len(plan['actions'])}个操作")
            return plan
            
        except Exception as e:
            logger.error(f"生成再平衡计划失败: {e}")
            return {
                'actions': [],
                'error': f"生成计划失败: {e}"
            }
    
    def _get_etf_current_price(self, etf_code):
        """获取ETF当前价格（简化实现）"""
        # 这里应该从数据库或API获取实时价格
        price_map = {
            '510330.XSHG': 4.785,   # 沪深300ETF
            '159915.XSHE': 3.095,   # 创业板ETF
            '510500.XSHG': 7.505,   # 中证500ETF
            '513100.XSHG': 1.860,   # 纳指ETF
            '159920.XSHE': 1.622,   # 恒生ETF
            '511260.XSHG': 134.315  # 国债ETF
        }
        return price_map.get(etf_code, 100.0)
    
    def _calculate_shares(self, amount, price, etf_code):
        """计算交易股数，确保最小交易单位"""
        if price == 0:
            return 0
            
        # 计算理论股数
        shares = int(amount / price)
        
        # 确定最小交易单位
        min_units = 100 if etf_code != '511260.XSHG' else 10  # 国债ETF最小10份
        
        # 调整到最小交易单位的整数倍
        shares = max(min_units, (shares // min_units) * min_units)
        
        return shares
    
    def _format_deviation_reason(self, etf_code: str, current_weight: Decimal, target_weight: Decimal) -> str:
        """格式化偏离原因"""
        tolerance = self.TOLERANCE_RANGES[etf_code]
        return (f"权重{float(current_weight):.1%} -> {float(target_weight):.1%} "
                f"(容忍区间: {float(tolerance['min']):.1%}-{float(tolerance['max']):.1%})")

if __name__ == '__main__':
    engine = RebalancingEngine()
    result = engine.check_rebalance_conditions()
    print("再平衡检查结果:")
    print(f"需要再平衡: {result['needs_rebalance']}")
    if result['deviations']:
        plan = engine.generate_rebalance_plan(result['deviations'], result['total_value'])
        print(f"生成计划操作数: {len(plan['actions'])}")
        for action in plan['actions']:
            print(f"  - {action['action_type']} {action['etf_code']}: ¥{action['planned_amount']:,.2f}")

"""
再平衡服务
"""

from decimal import Decimal, ROUND_HALF_UP
from typing import List, Dict, Any
from enum import Enum
import logging

logger = logging.getLogger(__name__)


class RebalanceType(Enum):
    """再平衡类型"""
    THRESHOLD = "THRESHOLD"
    ANNUAL = "ANNUAL"
    QUARTERLY = "QUARTERLY"


class RebalancingCalculator:
    """再平衡计算器"""
    
    MIN_TRADE_AMOUNT = Decimal('100')
    
    @staticmethod
    def calculate_rebalancing_orders(
        current_holdings: List[Dict[str, Any]],
        cash_balance: Decimal,
        new_investment: Decimal = Decimal('0'),
        rebalance_type: str = 'THRESHOLD'
    ) -> List[Dict[str, Any]]:
        """
        再平衡核心算法
        
        Args:
            current_holdings: 当前持仓 [{etf_code, current_value, current_price, quantity}]
            cash_balance: 可用现金
            new_investment: 当期投入资金
            rebalance_type: THRESHOLD | ANNUAL | QUARTERLY
        """
        from .config import StrategicConfig
        
        config = StrategicConfig()
        total_value = sum(h['current_value'] for h in current_holdings) + cash_balance
        total_investment = total_value + new_investment
        
        orders = []
        
        for asset in config.get_strategic_assets():
            # 当前持仓
            current = next((h for h in current_holdings if h['etf_code'] == asset.etf_code), None)
            current_value = Decimal(str(current['current_value'])) if current else Decimal('0')
            current_weight = current_value / total_investment if total_investment > 0 else Decimal('0')
            
            # 目标市值
            target_value = asset.target_weight * total_investment
            diff = target_value - current_value
            
            # 最小交易金额检查
            if abs(diff) < RebalancingCalculator.MIN_TRADE_AMOUNT:
                continue
            
            action = 'BUY' if diff > 0 else 'SELL'
            orders.append({
                'etf_code': asset.etf_code,
                'etf_name': asset.etf_name,
                'action': action,
                'amount': abs(diff),
                'current_weight': float(current_weight),
                'target_weight': float(asset.target_weight),
                'rebalance_type': rebalance_type,
            })
        
        return orders
    
    @staticmethod
    def check_threshold_rebalance(current_holdings: List[Dict], total_value: Decimal) -> Dict:
        """检查是否需要阈值再平衡"""
        from .config import StrategicConfig
        
        config = StrategicConfig()
        tolerance = config.calculate_dynamic_tolerance()
        
        for holding in current_holdings:
            etf_code = holding['etf_code']
            if etf_code in tolerance:
                tol = tolerance[etf_code]
                current_weight = Decimal(str(holding['current_weight']))
                
                if current_weight < tol['weight_min'] or current_weight > tol['weight_max']:
                    return {
                        'need_rebalance': True,
                        'etf_code': etf_code,
                        'current_weight': float(current_weight),
                        'weight_min': float(tol['weight_min']),
                        'weight_max': float(tol['weight_max']),
                    }
        
        return {'need_rebalance': False}

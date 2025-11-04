from decimal import Decimal, ROUND_HALF_UP
from typing import List, Dict, Any
import logging

logger = logging.getLogger(__name__)

class RebalancingEngine:
    """再平衡引擎 - 全新纯计算版本"""
    
    @staticmethod
    def calculate_rebalancing_orders(
        current_holdings: List[Dict[str, Any]],
        cash_balance: Decimal,
        strategic_assets: List[Dict[str, Any]], 
        new_investment: Decimal = Decimal('0'),
        rebalance_type: str = 'THRESHOLD'
    ) -> List[Dict[str, Any]]:
        """再平衡核心算法"""
        from app.rebalancing.calculator import RebalancingCalculator
        return RebalancingCalculator.calculate_rebalancing_orders(
            current_holdings, cash_balance, strategic_assets, new_investment, rebalance_type
        )

    @staticmethod
    def check_weight_thresholds(holdings: List[Dict[str, Any]], cash_balance: Decimal, strategic_assets: List[Dict[str, Any]]) -> bool:
        """检查权重阈值突破"""
        from app.rebalancing.calculator import RebalancingCalculator
        return RebalancingCalculator.check_weight_thresholds(holdings, cash_balance, strategic_assets)

# 保持向后兼容
RebalancingCalculator = RebalancingEngine

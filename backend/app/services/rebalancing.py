"""
再平衡服务 - 资产配置再平衡计算

功能说明：
- RebalanceType：再平衡类型（阈值/年度/季度）
- RebalancingCalculator：核心再平衡计算
  - 阈值再平衡：资产权重突破容忍区间时触发
  - 年度再平衡：每年12月30日执行
  - 季度再平衡：每季度初执行
  - 倾斜配置：向负偏离资产倾斜

使用方法：
    # 计算阈值再平衡订单
    orders = RebalancingCalculator.calculate_rebalancing_orders(
        holdings, cash, Decimal('0'), 'THRESHOLD'
    )

    # 检查是否需要再平衡
    result = RebalancingCalculator.check_threshold_rebalance(holdings, total_value)

    # 计算季度倾斜配置
    result = RebalancingCalculator.calculate_quarterly_rebalance(
        holdings, cash, Decimal('7500'), grid_enabled=True
    )
"""

from decimal import Decimal, ROUND_HALF_UP
from typing import List, Dict, Any
from enum import Enum
import logging

logger = logging.getLogger(__name__)


class RebalanceType(Enum):
    """
    再平衡类型枚举

    - THRESHOLD: 阈值再平衡（资产权重突破容忍区间）
    - ANNUAL: 年度再平衡（每年12月30日）
    - QUARTERLY: 季度再平衡（1/4/7/10月1日）
    """
    THRESHOLD = "THRESHOLD"
    ANNUAL = "ANNUAL"
    QUARTERLY = "QUARTERLY"


class RebalancingCalculator:
    """
    再平衡计算器

    功能：
    - 计算再平衡订单
    - 检查是否需要阈值再平衡
    - 计算季度倾斜配置
    - 支持定投资金分配

    Usage:
        orders = RebalancingCalculator.calculate_rebalancing_orders(
            holdings, cash, new_investment, 'THRESHOLD'
        )
    """
    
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
            current_holdings: 当前持仓 [{etf_code, current_value, current_price, quantity, current_weight}]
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
            # 当前持仓 - 优先使用数据库已有的 current_weight
            current = next((h for h in current_holdings if h['etf_code'] == asset.etf_code), None)
            current_value = Decimal(str(current['current_value'])) if current else Decimal('0')
            
            # 优先使用数据库预计算的 current_weight，避免重复计算
            if current and 'current_weight' in current:
                current_weight = Decimal(str(current['current_weight']))
            else:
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
                # 优先使用数据库预计算的 current_weight，避免重复计算
                if 'current_weight' in holding:
                    current_weight = Decimal(str(holding['current_weight']))
                else:
                    current_value = Decimal(str(holding.get('current_value', 0)))
                    current_weight = current_value / total_value if total_value > 0 else Decimal('0')
                
                if current_weight < tol['weight_min'] or current_weight > tol['weight_max']:
                    return {
                        'need_rebalance': True,
                        'etf_code': etf_code,
                        'current_weight': float(current_weight),
                        'weight_min': float(tol['weight_min']),
                        'weight_max': float(tol['weight_max']),
                    }
        
        return {'need_rebalance': False}
    
    @staticmethod
    def calculate_tilt_allocation(
        current_holdings: List[Dict[str, Any]],
        cash_balance: Decimal,
        investment_amount: Decimal,
        grid_enabled: bool = False,
        max_grid_ratio: float = 0.05
    ) -> Dict:
        """
        倾斜配置模式 - 动态模拟分配循环
        
        在季度定投再平衡时，若无资产突破容忍区间，则进入倾斜配置模式：
        1. 通过动态模拟循环，将资金分配给当前"目标权重 - 当前权重"值最大的ETF
        2. 确定资源投入的最终优先级，选择"最终负偏离冠军"
        3. 如果启用网格策略，还需要确定网格标的
        
        Returns:
            {
                'orders': 再平衡订单列表,
                'grid_target': 网格标的ETF代码 (如果启用网格),
                'deviation_champion': 最终负偏离冠军,
                'allocation_details': 分配详情
            }
        """
        from .config import StrategicConfig
        
        config = StrategicConfig()
        total_value = sum(h['current_value'] for h in current_holdings) + cash_balance
        
        # 计算当前权重和偏离度 - 优先使用数据库预计算值
        deviations = []
        for asset in config.get_strategic_assets():
            current = next((h for h in current_holdings if h['etf_code'] == asset.etf_code), None)
            current_value = Decimal(str(current['current_value'])) if current else Decimal('0')
            
            # 优先使用数据库预计算的 current_weight，避免重复计算
            if current and 'current_weight' in current:
                current_weight = Decimal(str(current['current_weight']))
            else:
                current_weight = current_value / total_value if total_value > 0 else Decimal('0')
            
            # 计算负偏离 (目标权重 - 当前权重)
            deviation = float(asset.target_weight - current_weight)
            deviations.append({
                'etf_code': asset.etf_code,
                'etf_name': asset.etf_name,
                'target_weight': float(asset.target_weight),
                'current_weight': float(current_weight),
                'deviation': deviation
            })
        
        # 按负偏离度排序，找到"最终负偏离冠军"
        sorted_by_deviation = sorted(deviations, key=lambda x: -x['deviation'])
        deviation_champion = sorted_by_deviation[0] if sorted_by_deviation else None
        
        # 动态模拟分配循环
        remaining_cash = investment_amount
        orders = []
        allocation_details = []
        
        while remaining_cash > Decimal('0'):
            # 重新计算当前状态下的偏离度
            current_deviations = []
            for asset in config.get_strategic_assets():
                # 考虑已分配的订单
                allocated = sum(o['amount'] for o in orders if o['etf_code'] == asset.etf_code)
                current = next((h for h in current_holdings if h['etf_code'] == asset.etf_code), None)
                current_value = Decimal(str(current['current_value'])) if current else Decimal('0')
                effective_value = current_value + allocated
                effective_weight = effective_value / (total_value + investment_amount)
                
                deviation = float(asset.target_weight - effective_weight)
                current_deviations.append({
                    'etf_code': asset.etf_code,
                    'etf_name': asset.etf_name,
                    'deviation': deviation,
                    'target_weight': float(asset.target_weight),
                    'effective_weight': float(effective_weight)
                })
            
            # 选择当前偏离最大的资产
            current_deviations.sort(key=lambda x: -x['deviation'])
            top_asset = current_deviations[0]
            
            if top_asset['deviation'] <= 0:
                break  # 所有资产都已达到或超过目标权重
            
            # 计算需要投入的金额
            target_total = (total_value + investment_amount) * Decimal(str(top_asset['target_weight']))
            current = next((h for h in current_holdings if h['etf_code'] == top_asset['etf_code']), None)
            current_value = Decimal(str(current['current_value'])) if current else Decimal('0')
            allocated = sum(o['amount'] for o in orders if o['etf_code'] == top_asset['etf_code'])
            needed = target_total - current_value - allocated
            
            # 分配金额（不超过剩余现金）
            allocate_amount = min(needed, remaining_cash)
            
            if allocate_amount > RebalancingCalculator.MIN_TRADE_AMOUNT:
                orders.append({
                    'etf_code': top_asset['etf_code'],
                    'etf_name': top_asset['etf_name'],
                    'action': 'BUY',
                    'amount': allocate_amount,
                    'current_weight': float(current_value / total_value),
                    'target_weight': top_asset['target_weight'],
                    'rebalance_type': 'QUARTERLY_TILT'
                })
                
                allocation_details.append({
                    'etf_code': top_asset['etf_code'],
                    'allocation': float(allocate_amount),
                    'remaining_cash': float(remaining_cash - allocate_amount),
                    'deviation_after': float(Decimal(str(top_asset['target_weight'])) - 
                        ((current_value + allocated + allocate_amount) / (total_value + investment_amount)))
                })
                
                remaining_cash -= allocate_amount
            else:
                break
        
        # 如果启用网格策略，选择最终负偏离冠军作为网格标的
        grid_target = None
        if grid_enabled and deviation_champion:
            # 检查网格资金限制（不超过主组合的5%）
            max_grid_cap = float(total_value * Decimal(str(max_grid_ratio)))
            if investment_amount > 0 and float(investment_amount) <= max_grid_cap:
                grid_target = deviation_champion['etf_code']
        
        return {
            'orders': orders,
            'grid_target': grid_target,
            'deviation_champion': deviation_champion,
            'allocation_details': allocation_details,
            'total_allocated': float(investment_amount - remaining_cash),
            'remaining_cash': float(remaining_cash)
        }
    
    @staticmethod
    def calculate_quarterly_rebalance(
        current_holdings: List[Dict[str, Any]],
        cash_balance: Decimal,
        investment_amount: Decimal,
        grid_enabled: bool = False
    ) -> Dict:
        """
        季度定投再平衡流程
        
        1. 检查是否有资产突破容忍区间
        2. 如果有，触发阈值再平衡
        3. 如果没有，进入倾斜配置模式
        """
        from .config import StrategicConfig
        
        config = StrategicConfig()
        total_value = sum(h['current_value'] for h in current_holdings) + cash_balance
        
        # 步骤1: 检查阈值再平衡
        threshold_result = RebalancingCalculator.check_threshold_rebalance(current_holdings, total_value)
        
        if threshold_result['need_rebalance']:
            # 触发阈值再平衡
            orders = RebalancingCalculator.calculate_rebalancing_orders(
                current_holdings, cash_balance, investment_amount, 'THRESHOLD'
            )
            return {
                'mode': 'THRESHOLD_REBALANCE',
                'reason': f"{threshold_result['etf_code']}突破容忍区间",
                'orders': orders,
                'trigger_info': threshold_result
            }
        else:
            # 进入倾斜配置模式
            tilt_result = RebalancingCalculator.calculate_tilt_allocation(
                current_holdings, cash_balance, investment_amount, grid_enabled
            )
            return {
                'mode': 'TILT_ALLOCATION',
                'reason': '无资产突破容忍区间，执行倾斜配置',
                **tilt_result
            }
    
    @staticmethod
    def calculate_annual_rebalance(
        current_holdings: List[Dict[str, Any]],
        cash_balance: Decimal,
        investment_amount: Decimal = Decimal('7500')
    ) -> Dict:
        """
        年度再平衡 - 系统性复位
        合并第一季度定投，无视阈值和盈亏，将所有资产一次性调整至目标权重
        """
        orders = RebalancingCalculator.calculate_rebalancing_orders(
            current_holdings, cash_balance, investment_amount, 'ANNUAL'
        )
        
        return {
            'mode': 'ANNUAL_REBALANCE',
            'reason': '年度系统性复位，合并Q1定投',
            'investment_amount': float(investment_amount),
            'orders': orders
        }
from decimal import Decimal, ROUND_HALF_UP
from typing import List, Dict, Any
import logging

logger = logging.getLogger(__name__)

class RebalancingCalculator:
    """再平衡计算器 - 纯计算逻辑"""
    
    @staticmethod
    def calculate_rebalancing_orders(
        current_holdings: List[Dict[str, Any]],
        cash_balance: Decimal,
        strategic_assets: List[Dict[str, Any]], 
        new_investment: Decimal = Decimal('0'),
        rebalance_type: str = 'THRESHOLD'
    ) -> List[Dict[str, Any]]:
        """再平衡核心算法"""
        try:
            logger.info(f"执行{rebalance_type}再平衡计算")
            
            # 计算总资产
            total_securities = sum(h['current_value'] for h in current_holdings)
            total_assets = total_securities + cash_balance
            new_total_assets = total_assets + new_investment
            
            logger.info(f"总资产: {total_assets}, 新总资产: {new_total_assets}")
            
            # 根据再平衡类型选择算法
            if rebalance_type in ['THRESHOLD', 'ANNUAL']:
                return RebalancingCalculator._calculate_full_rebalance(
                    current_holdings, strategic_assets, new_total_assets
                )
            else:  # QUARTERLY
                return RebalancingCalculator._calculate_tilted_allocation(
                    current_holdings, strategic_assets, new_investment
                )
                
        except Exception as e:
            logger.error(f"再平衡计算失败: {e}")
            return []
    
    @staticmethod
    def _calculate_full_rebalance(holdings: List[Dict[str, Any]], strategic_assets: List[Dict[str, Any]], new_total_assets: Decimal) -> List[Dict[str, Any]]:
        """完整再平衡算法"""
        asset_config = {a['etf_code']: a for a in strategic_assets}
        current_holding_map = {h['etf_code']: h for h in holdings}
        
        orders = []
        
        for etf_code, config in asset_config.items():
            target_weight = config['target_weight']
            target_value = (new_total_assets * target_weight).quantize(Decimal('0.01'))
            
            current_holding = current_holding_map.get(etf_code, {})
            current_value = current_holding.get('current_value', Decimal('0'))
            operation_amount = target_value - current_value
            
            # 最小交易金额检查
            if abs(operation_amount) >= Decimal('100'):
                action = 'BUY' if operation_amount > 0 else 'SELL'
                current_price = current_holding.get('current_price', Decimal('1'))
                
                # 计算限价（参考价 ±0.5%）
                limit_price_multiplier = Decimal('1.005') if action == 'BUY' else Decimal('0.995')
                limit_price = (current_price * limit_price_multiplier).quantize(Decimal('0.0001'))
                
                order = {
                    'etf_code': etf_code,
                    'action': action,
                    'amount': float(abs(operation_amount)),
                    'reference_price': float(current_price),
                    'limit_price': float(limit_price),
                    'target_weight': float(target_weight),
                    'current_weight': float(current_value / new_total_assets) if new_total_assets > 0 else 0.0,
                    'operation_amount': float(operation_amount)
                }
                orders.append(order)
        
        logger.info(f"完整再平衡生成 {len(orders)} 个订单")
        return orders
    
    @staticmethod
    def _calculate_tilted_allocation(holdings: List[Dict[str, Any]], strategic_assets: List[Dict[str, Any]], new_investment: Decimal) -> List[Dict[str, Any]]:
        """倾斜配置算法（仅买入）"""
        total_assets = sum(h['current_value'] for h in holdings)
        
        if total_assets == 0:
            return []
        
        # 计算权重负偏离
        deviations = []
        asset_config = {a['etf_code']: a for a in strategic_assets}
        current_holding_map = {h['etf_code']: h for h in holdings}
        
        for asset in strategic_assets:
            etf_code = asset['etf_code']
            target_weight = asset['target_weight']
            
            current_holding = current_holding_map.get(etf_code, {})
            current_value = current_holding.get('current_value', Decimal('0'))
            current_weight = current_value / total_assets if total_assets > 0 else Decimal('0')
            
            weight_deviation = target_weight - current_weight
            
            if weight_deviation > 0:
                deviations.append({
                    'etf_code': etf_code,
                    'deviation': weight_deviation,
                    'current_price': current_holding.get('current_price', Decimal('1'))
                })
        
        deviations.sort(key=lambda x: x['deviation'], reverse=True)
        
        orders = []
        remaining_investment = new_investment
        total_positive_deviation = sum(d['deviation'] for d in deviations)
        
        if total_positive_deviation > 0 and remaining_investment > 0:
            for deviation_info in deviations:
                if remaining_investment <= 0:
                    break
                    
                allocation_ratio = deviation_info['deviation'] / total_positive_deviation
                allocation_amount = (new_investment * allocation_ratio).quantize(Decimal('0.01'))
                allocation_amount = min(allocation_amount, remaining_investment)
                
                if allocation_amount >= Decimal('100'):
                    current_price = deviation_info['current_price']
                    limit_price = (current_price * Decimal('1.005')).quantize(Decimal('0.0001'))
                    
                    order = {
                        'etf_code': deviation_info['etf_code'],
                        'action': 'BUY',
                        'amount': float(allocation_amount),
                        'reference_price': float(current_price),
                        'limit_price': float(limit_price),
                        'allocation_ratio': float(allocation_ratio)
                    }
                    orders.append(order)
                    remaining_investment -= allocation_amount
        
        logger.info(f"倾斜配置分配: 总投资{new_investment}, 实际分配{new_investment - remaining_investment}, 订单数{len(orders)}")
        return orders

    @staticmethod
    def check_weight_thresholds(holdings: List[Dict[str, Any]], cash_balance: Decimal, strategic_assets: List[Dict[str, Any]]) -> bool:
        """检查权重阈值突破"""
        total_assets = sum(h['current_value'] for h in holdings) + cash_balance
        
        if total_assets == 0:
            return False
            
        asset_config = {a['etf_code']: a for a in strategic_assets}
        
        for holding in holdings:
            etf_code = holding['etf_code']
            current_value = holding['current_value']
            current_weight = current_value / total_assets
            
            if etf_code in asset_config:
                config = asset_config[etf_code]
                weight_min = config['weight_min']
                weight_max = config['weight_max']
                
                if current_weight < weight_min or current_weight > weight_max:
                    logger.info(f"权重突破容忍区间: {etf_code}, 当前权重: {current_weight:.2%}, 区间: [{weight_min:.2%}, {weight_max:.2%}]")
                    return True
        
        return False

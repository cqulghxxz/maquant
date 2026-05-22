# app/rebalancing/calculator.py
"""
再平衡计算器 - 投资宪法V3.3实现
支持阈值再平衡、年度再平衡、季度定投再平衡三种模式
"""

from decimal import Decimal, ROUND_HALF_UP
from typing import List, Dict, Any, Optional
import logging
from datetime import datetime
from enum import Enum

from app.core.strategic_config import StrategicConfig, StrategicAsset

logger = logging.getLogger(__name__)


class RebalanceType(Enum):
    """再平衡类型"""
    THRESHOLD = "THRESHOLD"      # 阈值再平衡 (4.2节)
    ANNUAL = "ANNUAL"            # 年度再平衡 (4.3节)
    QUARTERLY = "QUARTERLY"      # 季度定投再平衡 (4.4节)


class RebalancingCalculator:
    """再平衡计算器 - V3.3版本"""

    # 最小交易金额阈值
    MIN_TRADE_AMOUNT = Decimal('100')

    @staticmethod
    def calculate_rebalancing_orders(
        current_holdings: List[Dict[str, Any]],
        cash_balance: Decimal,
        strategic_assets: List[Dict[str, Any]] = None,
        new_investment: Decimal = Decimal('0'),
        rebalance_type: str = 'THRESHOLD'
    ) -> List[Dict[str, Any]]:
        """
        再平衡核心算法 - V3.3版

        Args:
            current_holdings: 当前持仓列表 [{etf_code, current_value, current_price, quantity}, ...]
            cash_balance: 可用现金余额
            strategic_assets: 战略资产配置(可选，默认使用StrategicConfig)
            new_investment: 当期投入资金
            rebalance_type: THRESHOLD | ANNUAL | QUARTERLY

        Returns:
            操作订单列表 [{etf_code, action, amount, ...}, ...]
        """
        try:
            # 获取战略配置
            if strategic_assets is None:
                strategic_assets = StrategicConfig.get_strategic_assets()

            # 转换为配置字典
            asset_config = {
                a.etf_code if isinstance(a, StrategicAsset) else a['etf_code']: a
                for a in strategic_assets
            }

            # 构建持仓映射
            holding_map = {h['etf_code']: h for h in current_holdings}

            # 计算总资产
            total_securities = sum(
                Decimal(str(h.get('current_value', 0))) for h in current_holdings
            )
            total_assets = total_securities + cash_balance
            new_total_assets = total_assets + new_investment

            logger.info(
                f"再平衡计算: 类型={rebalance_type}, "
                f"总资产={total_assets}, 新总资产={new_total_assets}, "
                f"新增投资={new_investment}"
            )

            # 根据再平衡类型选择算法
            if rebalance_type == RebalanceType.THRESHOLD.value:
                return RebalancingCalculator._threshold_rebalance(
                    holding_map, asset_config, cash_balance, total_assets
                )
            elif rebalance_type == RebalanceType.ANNUAL.value:
                return RebalancingCalculator._annual_rebalance(
                    holding_map, asset_config, new_total_assets
                )
            elif rebalance_type == RebalanceType.QUARTERLY.value:
                return RebalancingCalculator._quarterly_rebalance(
                    holding_map, asset_config, new_investment, cash_balance, total_assets
                )
            else:
                logger.warning(f"未知的再平衡类型: {rebalance_type}")
                return []

        except Exception as e:
            logger.error(f"再平衡计算失败: {e}")
            return []

    @staticmethod
    def _threshold_rebalance(
        holdings: Dict[str, Dict],
        config: Dict[str, Any],
        cash_balance: Decimal,
        total_assets: Decimal
    ) -> List[Dict[str, Any]]:
        """
        阈值再平衡 (4.2节)
        - 触发条件: 任一ETF实时权重突破容忍区间
        - 执行目标: 将偏离的ETF精确调整至目标权重
        - 投入资金: 0元
        """
        orders = []

        # 检查每个ETF的权重是否突破容忍区间
        for etf_code, asset in config.items():
            if isinstance(asset, StrategicAsset):
                target_weight = asset.target_weight
                weight_min = asset.weight_min
                weight_max = asset.weight_max
            else:
                target_weight = Decimal(str(asset.get('target_weight', 0)))
                weight_min = Decimal(str(asset.get('weight_min', 0)))
                weight_max = Decimal(str(asset.get('weight_max', 1)))

            holding = holdings.get(etf_code, {})
            current_value = Decimal(str(holding.get('current_value', 0)))

            if total_assets > 0:
                current_weight = current_value / total_assets
            else:
                current_weight = Decimal('0')

            # 检查是否突破容忍区间
            if current_weight < weight_min or current_weight > weight_max:
                # 计算目标市值
                target_value = (total_assets * target_weight).quantize(Decimal('0.01'))
                operation_amount = target_value - current_value

                if abs(operation_amount) >= RebalancingCalculator.MIN_TRADE_AMOUNT:
                    order = RebalancingCalculator._create_order(
                        etf_code, operation_amount, holding, target_weight, current_weight
                    )
                    orders.append(order)

                    logger.info(
                        f"阈值触发: {etf_code}, "
                        f"当前权重={current_weight:.2%}, 区间=[{weight_min:.2%}, {weight_max:.2%}], "
                        f"操作金额={operation_amount}"
                    )

        return orders

    @staticmethod
    def _annual_rebalance(
        holdings: Dict[str, Dict],
        config: Dict[str, Any],
        new_total_assets: Decimal
    ) -> List[Dict[str, Any]]:
        """
        年度再平衡 (4.3节)
        - 触发条件: 每年12月30日
        - 执行目标: 无视阈值和盈亏，将所有ETF精确调整至目标权重
        - 投入资金: 7500元(第一季度定投合并执行)
        """
        orders = []

        for etf_code, asset in config.items():
            if isinstance(asset, StrategicAsset):
                target_weight = asset.target_weight
            else:
                target_weight = Decimal(str(asset.get('target_weight', 0)))

            holding = holdings.get(etf_code, {})
            current_value = Decimal(str(holding.get('current_value', 0)))

            # 计算目标市值
            target_value = (new_total_assets * target_weight).quantize(Decimal('0.01'))
            operation_amount = target_value - current_value

            if abs(operation_amount) >= RebalancingCalculator.MIN_TRADE_AMOUNT:
                current_weight = current_value / new_total_assets if new_total_assets > 0 else Decimal('0')
                order = RebalancingCalculator._create_order(
                    etf_code, operation_amount, holding, target_weight, current_weight
                )
                orders.append(order)

        logger.info(f"年度再平衡生成 {len(orders)} 个订单")
        return orders

    @staticmethod
    def _quarterly_rebalance(
        holdings: Dict[str, Dict],
        config: Dict[str, Any],
        new_investment: Decimal,
        cash_balance: Decimal,
        total_assets: Decimal
    ) -> List[Dict[str, Any]]:
        """
        季度定投再平衡 (4.4节)
        - 触发条件: 4月1日、7月1日、10月1日
        - 核心目标: 优先使用新资金将组合推向目标配置
        - 决策逻辑:
          1. 若有资产突破容忍区间 → 阈值再平衡
          2. 若无突破 → 倾斜配置模式(买权重负偏离最大的ETF)
        """
        # 检查是否需要阈值再平衡
        threshold_orders = RebalancingCalculator._threshold_rebalance(
            holdings, config, cash_balance, total_assets
        )

        if threshold_orders:
            logger.info("季度定投: 检测到阈值触发，执行阈值再平衡")
            return threshold_orders

        # 无阈值触发 → 倾斜配置模式
        logger.info("季度定投: 无阈值触发，执行倾斜配置模式")
        return RebalancingCalculator._tilted_allocation(
            holdings, config, new_investment, total_assets
        )

    @staticmethod
    def _tilted_allocation(
        holdings: Dict[str, Dict],
        config: Dict[str, Any],
        new_investment: Decimal,
        total_assets: Decimal
    ) -> List[Dict[str, Any]]:
        """
        倾斜配置模式
        系统通过动态模拟循环，将资金分配给当前"目标权重-当前权重"值最大的ETF
        """
        if total_assets == 0 or new_investment <= 0:
            return []

        orders = []
        remaining_investment = new_investment

        # 计算所有ETF的权重负偏离
        deviations = []
        for etf_code, asset in config.items():
            if isinstance(asset, StrategicAsset):
                target_weight = asset.target_weight
            else:
                target_weight = Decimal(str(asset.get('target_weight', 0)))

            holding = holdings.get(etf_code, {})
            current_value = Decimal(str(holding.get('current_value', 0)))
            current_weight = current_value / total_assets if total_assets > 0 else Decimal('0')

            weight_deviation = target_weight - current_weight

            if weight_deviation > 0:  # 只考虑负偏离(需要买入)
                deviations.append({
                    'etf_code': etf_code,
                    'deviation': weight_deviation,
                    'current_price': Decimal(str(holding.get('current_price', 1))),
                    'target_weight': target_weight,
                    'current_weight': current_weight
                })

        if not deviations:
            logger.info("倾斜配置: 无负偏离ETF，全部资金保留现金")
            return []

        # 按负偏离排序
        deviations.sort(key=lambda x: x['deviation'], reverse=True)

        # 动态模拟分配循环
        total_negative_deviation = sum(d['deviation'] for d in deviations)

        for dev_info in deviations:
            if remaining_investment <= 0:
                break

            # 按负偏离比例分配资金
            allocation_ratio = dev_info['deviation'] / total_negative_deviation
            allocation_amount = (new_investment * allocation_ratio).quantize(Decimal('0.01'))
            allocation_amount = min(allocation_amount, remaining_investment)

            if allocation_amount >= RebalancingCalculator.MIN_TRADE_AMOUNT:
                current_price = dev_info['current_price']
                limit_price = (current_price * Decimal('1.005')).quantize(Decimal('0.0001'))

                order = {
                    'etf_code': dev_info['etf_code'],
                    'action': 'BUY',
                    'amount': float(allocation_amount),
                    'reference_price': float(current_price),
                    'limit_price': float(limit_price),
                    'allocation_ratio': float(allocation_ratio),
                    'current_weight': float(dev_info['current_weight']),
                    'target_weight': float(dev_info['target_weight']),
                    'mode': 'TILTED_ALLOCATION'
                }
                orders.append(order)
                remaining_investment -= allocation_amount

        logger.info(
            f"倾斜配置: 总投资={new_investment}, "
            f"实际分配={new_investment - remaining_investment}, "
            f"订单数={len(orders)}"
        )
        return orders

    @staticmethod
    def _create_order(
        etf_code: str,
        operation_amount: Decimal,
        holding: Dict[str, Any],
        target_weight: Decimal,
        current_weight: Decimal
    ) -> Dict[str, Any]:
        """创建操作订单"""
        action = 'BUY' if operation_amount > 0 else 'SELL'
        abs_amount = abs(operation_amount)
        current_price = Decimal(str(holding.get('current_price', 1)))

        # 计算限价(参考价±0.5%)
        limit_multiplier = Decimal('1.005') if action == 'BUY' else Decimal('0.995')
        limit_price = (current_price * limit_multiplier).quantize(Decimal('0.0001'))

        return {
            'etf_code': etf_code,
            'action': action,
            'amount': float(abs_amount),
            'reference_price': float(current_price),
            'limit_price': float(limit_price),
            'target_weight': float(target_weight),
            'current_weight': float(current_weight),
            'deviation': float(target_weight - current_weight),
            'mode': 'FULL_REBALANCE'
        }

    @staticmethod
    def check_weight_thresholds(
        holdings: List[Dict[str, Any]],
        cash_balance: Decimal,
        strategic_assets: List[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        检查权重阈值突破 - 返回详细偏离信息

        Returns:
            {
                'needs_rebalance': bool,
                'deviations': [{etf_code, current_weight, target_weight, min, max, deviation}, ...],
                'total_assets': Decimal
            }
        """
        if strategic_assets is None:
            strategic_assets = StrategicConfig.get_strategic_assets()

        # 转换为配置字典
        asset_config = {
            a.etf_code if isinstance(a, StrategicAsset) else a['etf_code']: a
            for a in strategic_assets
        }

        # 计算总资产
        total_assets = sum(
            Decimal(str(h.get('current_value', 0))) for h in holdings
        ) + cash_balance

        deviations = []
        needs_rebalance = False

        for holding in holdings:
            etf_code = holding['etf_code']
            current_value = Decimal(str(holding.get('current_value', 0)))
            current_weight = current_value / total_assets if total_assets > 0 else Decimal('0')

            if etf_code in asset_config:
                asset = asset_config[etf_code]
                if isinstance(asset, StrategicAsset):
                    target_weight = asset.target_weight
                    weight_min = asset.weight_min
                    weight_max = asset.weight_max
                else:
                    target_weight = Decimal(str(asset.get('target_weight', 0)))
                    weight_min = Decimal(str(asset.get('weight_min', 0)))
                    weight_max = Decimal(str(asset.get('weight_max', 1)))

                weight_deviation = target_weight - current_weight

                dev_info = {
                    'etf_code': etf_code,
                    'current_weight': float(current_weight),
                    'target_weight': float(target_weight),
                    'weight_min': float(weight_min),
                    'weight_max': float(weight_max),
                    'deviation': float(weight_deviation),
                    'is_breach': current_weight < weight_min or current_weight > weight_max
                }
                deviations.append(dev_info)

                if dev_info['is_breach']:
                    needs_rebalance = True

        return {
            'needs_rebalance': needs_rebalance,
            'deviations': deviations,
            'total_assets': float(total_assets)
        }

    @staticmethod
    def calculate_dividend_reinvestment(
        holdings: List[Dict[str, Any]],
        cash_balance: Decimal
    ) -> Decimal:
        """
        计算累计股息再投资金额
        股息到账后成为现金的一部分，会通过再平衡算法自动配置
        """
        # 简化实现: 现金余额中包含股息
        # 实际实现需要从数据库查询累计股息记录
        return cash_balance


# 向后兼容别名
class RebalancingCalculatorLegacy:
    """向后兼容的计算器类"""

    @staticmethod
    def calculate_rebalancing_orders(
        current_holdings: List[Dict[str, Any]],
        cash_balance: Decimal,
        strategic_assets: List[Dict[str, Any]],
        new_investment: Decimal = Decimal('0'),
        rebalance_type: str = 'THRESHOLD'
    ) -> List[Dict[str, Any]]:
        """向后兼容方法"""
        return RebalancingCalculator.calculate_rebalancing_orders(
            current_holdings, cash_balance, strategic_assets,
            new_investment, rebalance_type
        )

    @staticmethod
    def check_weight_thresholds(
        holdings: List[Dict[str, Any]],
        cash_balance: Decimal,
        strategic_assets: List[Dict[str, Any]]
    ) -> bool:
        """向后兼容方法"""
        result = RebalancingCalculator.check_weight_thresholds(
            holdings, cash_balance, strategic_assets
        )
        return result['needs_rebalance']


# 保持向后兼容
RebalancingCalculatorLegacy = RebalancingCalculator

# app/investment/grid_strategy.py
"""
网格投资策略 - 投资宪法V3.3附录二实现
基于服务于组合长期战略目标的季度网格投资策略
"""

from decimal import Decimal, ROUND_HALF_UP
from typing import List, Dict, Any, Optional
from dataclasses import dataclass
from enum import Enum
import logging
from datetime import datetime

from app.core.strategic_config import StrategicConfig

logger = logging.getLogger(__name__)


class GridStatus(Enum):
    """网格状态"""
    ACTIVE = "ACTIVE"           # 运行中
    BROKEN = "BROKEN"           # 破网(触发下沿买入)
    TERMINATED = "TERMINATED"   # 已终止(季度重置)


@dataclass
class GridConfig:
    """网格配置"""
    etf_code: str
    baseline_price: Decimal      # 基准价格(网格中心)
    upper_price: Decimal          # 上沿价格
    lower_price: Decimal          # 下沿价格
    grid_count: int               # 网格数量
    amount_per_grid: Decimal      # 每格金额
    total_capital: Decimal        # 总资金

    @classmethod
    def create_default(cls, etf_code: str, baseline_price: Decimal) -> 'GridConfig':
        """
        创建默认网格配置
        参数: ±15%价格区间、7格、每格约¥1,500
        """
        upper_limit = baseline_price * Decimal('1.15')   # +15%
        lower_limit = baseline_price * Decimal('0.85')   # -15%
        grid_count = 7

        # 根据总资金和网格数计算每格金额
        # 总资金不超过主组合的5%
        # 这里使用默认值，实际由外部计算后传入
        amount_per_grid = Decimal('1500')

        return cls(
            etf_code=etf_code,
            baseline_price=baseline_price,
            upper_price=upper_limit.quantize(Decimal('0.001')),
            lower_price=lower_limit.quantize(Decimal('0.001')),
            grid_count=grid_count,
            amount_per_grid=amount_per_grid,
            total_capital=amount_per_grid * grid_count
        )


@dataclass
class GridOrder:
    """网格订单"""
    grid_level: int           # 网格层级(1-7)
    trigger_price: Decimal    # 触发价格
    action: str               # BUY 或 SELL
    amount: Decimal           # 金额
    quantity: int             # 数量
    status: str               # PENDING / FILLED / CANCELLED


@dataclass
class GridState:
    """网格状态"""
    config: GridConfig
    status: GridStatus
    current_price: Decimal
    filled_orders: List[GridOrder]
    current_positions: Dict[int, int]  # {grid_level: quantity}
    created_at: datetime
    updated_at: datetime

    def to_dict(self) -> Dict[str, Any]:
        return {
            'etf_code': self.config.etf_code,
            'status': self.status.value,
            'baseline_price': float(self.config.baseline_price),
            'current_price': float(self.current_price),
            'grid_count': self.config.grid_count,
            'filled_orders': [
                {
                    'grid_level': o.grid_level,
                    'trigger_price': float(o.trigger_price),
                    'action': o.action,
                    'amount': float(o.amount),
                    'quantity': o.quantity,
                    'status': o.status
                }
                for o in self.filled_orders
            ],
            'current_positions': self.current_positions,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }


class GridStrategyEngine:
    """网格策略引擎"""

    # 网格配置参数
    PRICE_RANGE_RATIO = Decimal('0.15')   # ±15%
    GRID_COUNT = 7
    AMOUNT_PER_GRID_RATIO = Decimal('0.05')  # 总资金不超过主组合的5%

    @classmethod
    def select_grid_target(
        cls,
        holdings: List[Dict[str, Any]],
        total_portfolio_value: Decimal,
        strategic_assets: List[Any] = None
    ) -> Optional[Dict[str, Any]]:
        """
        遴选网格标的

        规则: 在季度再平衡日，当主组合进入"倾斜配置"模式时，
        系统遴选"目标权重-当前权重"值最大的那只权益类ETF作为网格标的

        Args:
            holdings: 当前持仓列表
            total_portfolio_value: 主组合总资产
            strategic_assets: 战略资产配置

        Returns:
            网格标的信息或None
        """
        if strategic_assets is None:
            strategic_assets = StrategicConfig.get_strategic_assets()

        if total_portfolio_value <= 0:
            return None

        holding_map = {h['etf_code']: h for h in holdings}
        max_deviation = Decimal('-1')
        selected_etf = None
        selected_info = None

        for asset in strategic_assets:
            if not StrategicConfig.is_equity_etf(asset.etf_code):
                continue

            holding = holding_map.get(asset.etf_code, {})
            current_value = Decimal(str(holding.get('current_value', 0)))
            current_weight = current_value / total_portfolio_value
            deviation = asset.target_weight - current_weight

            if deviation > max_deviation:
                max_deviation = deviation
                selected_etf = asset.etf_code
                selected_info = {
                    'etf_code': asset.etf_code,
                    'etf_name': asset.etf_name,
                    'target_weight': float(asset.target_weight),
                    'current_weight': float(current_weight),
                    'deviation': float(deviation),
                    'current_price': float(holding.get('current_price', 0)),
                    'is_negative_deviation': deviation > 0
                }

        if selected_info and selected_info['is_negative_deviation']:
            logger.info(f"网格标的遴选: {selected_etf}, 负偏离={max_deviation:.2%}")
            return selected_info

        logger.info("网格标的遴选: 无合适的负偏离ETF，不启动网格")
        return None

    @classmethod
    def calculate_grid_capital(
        cls,
        total_portfolio_value: Decimal
    ) -> Decimal:
        """
        计算网格总资金

        规则: 网格总资金不超过主组合总资产的5%
        """
        max_capital = total_portfolio_value * cls.AMOUNT_PER_GRID_RATIO
        return max_capital.quantize(Decimal('1'))

    @classmethod
    def create_grid_config(
        cls,
        etf_code: str,
        baseline_price: Decimal,
        total_portfolio_value: Decimal
    ) -> GridConfig:
        """
        创建网格配置

        Args:
            etf_code: ETF代码
            baseline_price: 基准价格(当前价)
            total_portfolio_value: 主组合总资产
        """
        # 计算网格总资金(不超过主组合的5%)
        total_capital = cls.calculate_grid_capital(total_portfolio_value)

        # 计算上下沿
        upper_limit = baseline_price * (Decimal('1') + cls.PRICE_RANGE_RATIO)
        lower_limit = baseline_price * (Decimal('1') - cls.PRICE_RANGE_RATIO)

        # 计算每格金额
        amount_per_grid = (total_capital / cls.GRID_COUNT).quantize(Decimal('1'))

        return GridConfig(
            etf_code=etf_code,
            baseline_price=baseline_price.quantize(Decimal('0.001')),
            upper_price=upper_limit.quantize(Decimal('0.001')),
            lower_price=lower_limit.quantize(Decimal('0.001')),
            grid_count=cls.GRID_COUNT,
            amount_per_grid=amount_per_grid,
            total_capital=amount_per_grid * cls.GRID_COUNT
        )

    @classmethod
    def generate_grid_levels(cls, config: GridConfig) -> List[Dict[str, Any]]:
        """
        生成网格层级

        返回: [{level, trigger_price, action, amount, quantity}, ...]
        """
        price_range = config.upper_price - config.lower_price
        grid_step = price_range / (config.grid_count - 1)

        levels = []
        for i in range(config.grid_count):
            trigger_price = config.lower_price + (grid_step * i)
            trigger_price = trigger_price.quantize(Decimal('0.001'))

            # 底层买入，上层卖出
            action = 'BUY' if i < config.grid_count // 2 else 'SELL'

            # 计算每格数量
            quantity = int(config.amount_per_grid / trigger_price)

            levels.append({
                'level': i + 1,
                'trigger_price': float(trigger_price),
                'action': action,
                'amount': float(config.amount_per_grid),
                'quantity': quantity
            })

        return levels

    @classmethod
    def check_break_net(
        cls,
        current_price: Decimal,
        grid_config: GridConfig
    ) -> bool:
        """
        检查是否破网(价格触及下沿)

        破网定义: 价格跌至网格下沿并完成最终买入
        """
        return current_price <= grid_config.lower_price

    @classmethod
    def get_next_grid_order(
        cls,
        current_price: Decimal,
        grid_config: GridConfig,
        filled_levels: List[int]
    ) -> Optional[Dict[str, Any]]:
        """
        获取下一个待执行的网格订单

        Args:
            current_price: 当前价格
            grid_config: 网格配置
            filled_levels: 已成交的层级列表
        """
        price_range = grid_config.upper_price - grid_config.lower_price
        grid_step = price_range / (grid_config.grid_count - 1)

        # 找到当前价格对应的层级
        distance_from_lower = current_price - grid_config.lower_price
        current_level = int(distance_from_lower / grid_step) + 1
        current_level = max(1, min(current_level, grid_config.grid_count))

        # 查找最近未成交且应该买入的层级
        for level in range(current_level, 0, -1):
            if level not in filled_levels:
                trigger_price = grid_config.lower_price + (grid_step * (level - 1))
                trigger_price = trigger_price.quantize(Decimal('0.001'))

                if current_price <= trigger_price:
                    action = 'BUY'
                    quantity = int(grid_config.amount_per_grid / trigger_price)

                    return {
                        'level': level,
                        'trigger_price': float(trigger_price),
                        'action': action,
                        'amount': float(grid_config.amount_per_grid),
                        'quantity': quantity,
                        'status': 'PENDING'
                    }

        return None

    @classmethod
    def calculate_grid_profit(
        cls,
        filled_orders: List[Dict[str, Any]],
        final_sell_price: Decimal,
        grid_config: GridConfig
    ) -> Dict[str, Any]:
        """
        计算网格收益

        假设在季度末按final_sell_price全部卖出
        """
        total_cost = Decimal('0')
        total_quantity = 0

        for order in filled_orders:
            if order['action'] == 'BUY':
                total_cost += Decimal(str(order['amount']))
                total_quantity += order['quantity']

        if total_quantity == 0:
            return {'profit': 0, 'profit_ratio': 0, 'status': 'NO_POSITION'}

        avg_cost = total_cost / total_quantity
        sell_value = final_sell_price * total_quantity
        profit = sell_value - total_cost
        profit_ratio = profit / total_cost if total_cost > 0 else Decimal('0')

        return {
            'total_cost': float(total_cost),
            'total_quantity': total_quantity,
            'avg_cost': float(avg_cost),
            'final_sell_price': float(final_sell_price),
            'sell_value': float(sell_value),
            'profit': float(profit),
            'profit_ratio': float(profit_ratio)
        }

    @classmethod
    def merge_to_main_portfolio(
        cls,
        grid_state: GridState,
        current_price: Decimal
    ) -> Dict[str, Any]:
        """
        将网格持仓合并回主组合

        触发条件:
        1. 到达下个季度(无条件终止)
        2. 期间破网(立即终止)
        """
        total_shares = sum(grid_state.current_positions.values())
        total_value = total_shares * current_price

        return {
            'status': 'MERGED',
            'etf_code': grid_state.config.etf_code,
            'total_shares': total_shares,
            'total_value': float(total_value),
            'current_price': float(current_price),
            'merge_reason': 'BREAK_NET' if grid_state.status == GridStatus.BROKEN else 'QUARTERLY_RESET',
            'filled_orders_count': len(grid_state.filled_orders),
            'grid_summary': grid_state.to_dict()
        }


class QuarterlyGridManager:
    """季度网格管理器"""

    def __init__(self):
        self.current_grid: Optional[GridState] = None

    def initialize_grid(
        self,
        holdings: List[Dict[str, Any]],
        total_portfolio_value: Decimal,
        current_prices: Dict[str, Decimal]
    ) -> Optional[GridState]:
        """
        初始化季度网格

        在季度再平衡日调用
        """
        # 1. 遴选网格标的
        target = GridStrategyEngine.select_grid_target(
            holdings, total_portfolio_value
        )

        if not target:
            logger.info("季度网格: 无合适的网格标的")
            return None

        # 2. 创建网格配置
        etf_code = target['etf_code']
        baseline_price = Decimal(str(target['current_price']))

        config = GridStrategyEngine.create_grid_config(
            etf_code, baseline_price, total_portfolio_value
        )

        # 3. 创建网格状态
        grid_state = GridState(
            config=config,
            status=GridStatus.ACTIVE,
            current_price=baseline_price,
            filled_orders=[],
            current_positions={},
            created_at=datetime.now(),
            updated_at=datetime.now()
        )

        self.current_grid = grid_state
        logger.info(f"季度网格初始化: {etf_code}, 总资金={config.total_capital}")

        return grid_state

    def update_grid(self, current_price: Decimal) -> Optional[Dict[str, Any]]:
        """
        更新网格状态

        检查是否触发新订单或破网
        """
        if not self.current_grid or self.current_grid.status != GridStatus.ACTIVE:
            return None

        self.current_grid.current_price = current_price
        self.current_grid.updated_at = datetime.now()

        # 检查是否破网
        if GridStrategyEngine.check_break_net(
            current_price, self.current_grid.config
        ):
            self.current_grid.status = GridStatus.BROKEN
            logger.warning(f"网格破网: {self.current_grid.config.etf_code}")
            return {
                'event': 'BREAK_NET',
                'action': 'MERGE_TO_MAIN_PORTFOLIO',
                'grid_state': self.current_grid.to_dict()
            }

        # 检查是否有待执行的订单
        filled_levels = [o.grid_level for o in self.current_grid.filled_orders]
        next_order = GridStrategyEngine.get_next_grid_order(
            current_price, self.current_grid.config, filled_levels
        )

        if next_order:
            return {
                'event': 'ORDER_TRIGGERED',
                'order': next_order,
                'grid_state': self.current_grid.to_dict()
            }

        return None

    def record_filled_order(self, order: Dict[str, Any]):
        """记录已成交订单"""
        if not self.current_grid:
            return

        grid_order = GridOrder(
            grid_level=order['level'],
            trigger_price=Decimal(str(order['trigger_price'])),
            action=order['action'],
            amount=Decimal(str(order['amount'])),
            quantity=order['quantity'],
            status='FILLED'
        )

        self.current_grid.filled_orders.append(grid_order)

        # 更新持仓
        if grid_order.action == 'BUY':
            self.current_grid.current_positions[grid_order.grid_level] = (
                self.current_grid.current_positions.get(grid_order.grid_level, 0) +
                grid_order.quantity
            )

        self.current_grid.updated_at = datetime.now()

    def reset_grid(self) -> Optional[Dict[str, Any]]:
        """
        重置网格(季度末)

        返回合并信息
        """
        if not self.current_grid:
            return None

        merge_info = GridStrategyEngine.merge_to_main_portfolio(
            self.current_grid, self.current_grid.current_price
        )

        self.current_grid = None
        logger.info("季度网格重置完成")

        return merge_info

    def get_current_grid(self) -> Optional[GridState]:
        """获取当前网格状态"""
        return self.current_grid


# 全局网格管理器实例
grid_manager = QuarterlyGridManager()


def get_grid_manager() -> QuarterlyGridManager:
    """获取网格管理器实例"""
    return grid_manager

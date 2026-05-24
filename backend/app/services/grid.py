"""
网格策略服务

功能说明：
- GridStatus：网格状态（NORMAL/BROKEN/PAUSED/TERMINATED）
- GridState：网格运行状态管理
- GridConfig：网格参数配置（7格、±15%、破网20%、资金上限5%）
- GridStrategyEngine：网格策略引擎
  - 标的遴选：选择"最终负偏离冠军"作为网格标的
  - 破网检查：价格波动超过20%触发破网
  - 资金管理：网格资金不超过主组合的5%
  - 破网兜底：破网后自动合并回主组合

使用方法：
    # 检查网格是否破网
    is_broken = GridStrategyEngine.check_breakage(grid_state)

    # 选择网格标的
    target = GridStrategyEngine.select_target(deviations, total_portfolio_value, investment_amount)

    # 检查资金上限
    allowed = GridStrategyEngine.check_fund_limit(investment_amount, total_portfolio_value)
"""

from enum import Enum
from typing import Dict, Optional, List
from datetime import datetime
import logging

logger = logging.getLogger(__name__)


# ========== 网格策略 ==========

class GridStatus(Enum):
    """
    网格状态枚举

    - NORMAL: 网格正常运行
    - BROKEN: 网格已破（价格超出±20%）
    - PAUSED: 网格暂停（等待主组合操作）
    - TERMINATED: 网格终止（已合并回主组合）
    """
    NORMAL = "NORMAL"
    BROKEN = "BROKEN"      # 破网
    PAUSED = "PAUSED"      # 暂停
    TERMINATED = "TERMINATED"  # 终止


class GridState:
    """
    网格运行状态

    Attributes:
        id: 网格实例ID
        etf_code: 网格标的ETF代码
        reference_price: 基准价格（网格建立时的价格）
        current_price: 当前价格
        status: 网格状态（GridStatus枚举）
        grid_capital: 网格投入资金
        position_value: 当前持仓市值
        cash_balance: 网格现金余额
        last_update: 最后更新时间
        created_at: 创建时间
    """
    def __init__(self, etf_code: str, current_price: float, grid_capital: float = 0):
        self.id = None
        self.etf_code = etf_code
        self.reference_price = current_price
        self.current_price = current_price
        self.status = GridStatus.NORMAL
        self.grid_capital = grid_capital
        self.position_value = 0.0
        self.cash_balance = grid_capital
        self.last_update = datetime.now()
        self.created_at = datetime.now()


class GridConfig:
    """
    网格策略配置（与网格投资策略文档V3.3一致）

    Attributes:
        GRID_COUNT: 网格数量（默认7格）
        PRICE_RANGE: 价格波动范围（默认±15%）
        BROKEN_THRESHOLD: 破网阈值（默认20%）
        MAX_GRID_RATIO: 网格资金占主组合的最大比例（5%）
        MIN_TRADE_AMOUNT: 最小交易金额（100元）
    """
    GRID_COUNT = 7
    PRICE_RANGE = 0.15      # ±15%价格区间
    BROKEN_THRESHOLD = 0.20  # 破网阈值20%
    MAX_GRID_RATIO = 0.05    # 网格资金不超过主组合的5%
    MIN_TRADE_AMOUNT = 100   # 最小交易金额


class GridStrategyEngine:
    """
    网格策略引擎

    功能：
    - 标的遴选：选择"最终负偏离冠军"作为网格标的
    - 资金检查：确保网格资金不超过主组合的5%
    - 破网检查：价格波动超过20%触发破网
    - 破网兜底：破网后执行资产合并回主组合
    - 生命周期管理：正常运行/暂停/终止

    Usage:
        is_broken = GridStrategyEngine.check_breakage(grid_state)
        target = GridStrategyEngine.select_target(deviations, total_value, investment)
        result = GridStrategyEngine.handle_grid_cycle(grid_state, main_portfolio_value)
    """
    
    @staticmethod
    def check_fund_limit(grid_capital: float, main_portfolio_value: float) -> Dict:
        """
        检查网格资金是否符合限额要求
        
        根据网格投资策略文档：网格总资金不得超过主组合总资产的5%
        
        Args:
            grid_capital: 计划投入网格的资金
            main_portfolio_value: 主组合总资产
            
        Returns:
            {
                'allowed': 是否允许启动网格,
                'max_allowed': 最大允许投入金额,
                'current_ratio': 当前比例,
                'message': 说明信息
            }
        """
        max_allowed = main_portfolio_value * GridConfig.MAX_GRID_RATIO
        current_ratio = grid_capital / main_portfolio_value if main_portfolio_value > 0 else 0
        
        if current_ratio > GridConfig.MAX_GRID_RATIO:
            return {
                'allowed': False,
                'max_allowed': round(max_allowed, 2),
                'current_ratio': round(current_ratio * 100, 2),
                'max_ratio': GridConfig.MAX_GRID_RATIO * 100,
                'message': f"网格资金{grid_capital:.2f}超过主组合{main_portfolio_value:.2f}的5%限额"
            }
        
        return {
            'allowed': True,
            'max_allowed': round(max_allowed, 2),
            'current_ratio': round(current_ratio * 100, 2),
            'max_ratio': GridConfig.MAX_GRID_RATIO * 100,
            'message': "资金限额检查通过"
        }
    
    @staticmethod
    def select_target(
        deviations: List[Dict],
        main_portfolio_value: float,
        investment_amount: float
    ) -> Dict:
        """
        选择网格标的 - 遴选"最终负偏离冠军"
        
        根据季度再平衡时的动态模拟分配循环结果，选择"目标权重 - 当前权重"值最大的权益类ETF
        
        Args:
            deviations: 各ETF的偏离度列表，每个元素包含 {'etf_code', 'etf_name', 'deviation'}
            main_portfolio_value: 主组合总资产
            investment_amount: 计划投入网格的资金
            
        Returns:
            {
                'selected': 是否成功选择标的,
                'etf_code': 选中的ETF代码,
                'etf_name': ETF名称,
                'deviation': 负偏离度,
                'fund_check': 资金限额检查结果,
                'message': 说明信息
            }
        """
        # 检查资金限额
        fund_check = GridStrategyEngine.check_fund_limit(investment_amount, main_portfolio_value)
        
        if not fund_check['allowed']:
            return {
                'selected': False,
                'etf_code': None,
                'etf_name': None,
                'deviation': None,
                'fund_check': fund_check,
                'message': fund_check['message']
            }
        
        # 筛选权益类ETF（排除国债/现金）
        equity_deviations = [d for d in deviations if d.get('etf_code') not in ['511260.XSHG']]
        
        if not equity_deviations:
            return {
                'selected': False,
                'etf_code': None,
                'etf_name': None,
                'deviation': None,
                'fund_check': fund_check,
                'message': "无可选的权益类ETF标的"
            }
        
        # 按负偏离度降序排序，找到"最终负偏离冠军"
        sorted_deviations = sorted(equity_deviations, key=lambda x: -x.get('deviation', 0))
        champion = sorted_deviations[0]
        
        return {
            'selected': True,
            'etf_code': champion['etf_code'],
            'etf_name': champion['etf_name'],
            'deviation': champion['deviation'],
            'fund_check': fund_check,
            'message': f"选中网格标的: {champion['etf_name']}({champion['etf_code']}), 负偏离: {champion['deviation']:.2%}"
        }
    
    @staticmethod
    def check_breakage(grid_state: GridState) -> Dict:
        """
        检查网格是否破网
        
        当价格跌至网格下沿并完成最终买入时，视为"破网"
        
        Args:
            grid_state: 网格状态对象
            
        Returns:
            {
                'broken': 是否已破网,
                'price_change': 当前价格相对于基准价格的变化比例,
                'threshold': 破网阈值,
                'message': 说明信息
            }
        """
        if not grid_state:
            return {
                'broken': False,
                'price_change': 0,
                'threshold': GridConfig.BROKEN_THRESHOLD,
                'message': "网格状态为空"
            }
        
        current = grid_state.current_price
        reference = grid_state.reference_price
        
        if reference == 0:
            return {
                'broken': False,
                'price_change': 0,
                'threshold': GridConfig.BROKEN_THRESHOLD,
                'message': "基准价格为0"
            }
        
        # 计算价格变化比例
        price_change = abs((current - reference) / reference)
        broken = price_change > GridConfig.BROKEN_THRESHOLD
        
        return {
            'broken': broken,
            'price_change': round(price_change * 100, 2),
            'threshold': GridConfig.BROKEN_THRESHOLD * 100,
            'message': f"破网检查: {'已破网' if broken else '正常'}, 当前变化: {price_change:.2%}, 阈值: {GridConfig.BROKEN_THRESHOLD * 100}%"
        }
    
    @staticmethod
    def merge_to_main_portfolio(grid_state: GridState) -> Dict:
        """
        破网兜底 - 将网格资产合并回主组合
        
        根据网格投资策略文档：当破网发生时，立即将网格的所有持仓与现金合并回主组合
        
        Args:
            grid_state: 网格状态对象
            
        Returns:
            {
                'success': 是否成功,
                'etf_code': 网格标的ETF代码,
                'position_value': 持仓市值,
                'cash_balance': 现金余额,
                'total_amount': 合并总金额,
                'message': 说明信息
            }
        """
        if not grid_state:
            return {
                'success': False,
                'etf_code': None,
                'position_value': 0,
                'cash_balance': 0,
                'total_amount': 0,
                'message': "网格状态为空"
            }
        
        # 更新网格状态为终止
        grid_state.status = GridStatus.TERMINATED
        grid_state.last_update = datetime.now()
        
        total_amount = grid_state.position_value + grid_state.cash_balance
        
        logger.info(f"网格破网兜底: 将{grid_state.etf_code}的持仓{grid_state.position_value:.2f}和现金{grid_state.cash_balance:.2f}合并回主组合")
        
        return {
            'success': True,
            'etf_code': grid_state.etf_code,
            'position_value': round(grid_state.position_value, 2),
            'cash_balance': round(grid_state.cash_balance, 2),
            'total_amount': round(total_amount, 2),
            'message': f"成功将网格资产({total_amount:.2f})合并回主组合，本次网格运行终止"
        }
    
    @staticmethod
    def handle_grid_cycle(
        grid_state: GridState,
        main_portfolio_value: float,
        current_price: float = None
    ) -> Dict:
        """
        处理网格周期 - 检查状态并执行相应操作
        
        Args:
            grid_state: 网格状态对象
            main_portfolio_value: 主组合总资产
            current_price: 当前价格（可选，用于更新）
            
        Returns:
            {
                'status': 网格状态,
                'action': 执行的操作(BROKEN_MERGE / NORMAL / PAUSED),
                'result': 操作结果详情
            }
        """
        if not grid_state:
            return {
                'status': 'NONE',
                'action': 'NONE',
                'result': {'message': '网格状态为空'}
            }
        
        # 更新当前价格
        if current_price is not None:
            grid_state.current_price = current_price
            grid_state.last_update = datetime.now()
        
        # 检查是否破网
        breakage_result = GridStrategyEngine.check_breakage(grid_state)
        
        if breakage_result['broken']:
            # 执行破网兜底
            merge_result = GridStrategyEngine.merge_to_main_portfolio(grid_state)
            return {
                'status': GridStatus.TERMINATED.value,
                'action': 'BROKEN_MERGE',
                'result': merge_result
            }
        
        # 检查资金限额是否仍然符合要求
        if grid_state.status == GridStatus.NORMAL:
            fund_check = GridStrategyEngine.check_fund_limit(
                grid_state.grid_capital, 
                main_portfolio_value
            )
            if not fund_check['allowed']:
                # 资金超限，暂停网格
                grid_state.status = GridStatus.PAUSED
                grid_state.last_update = datetime.now()
                return {
                    'status': GridStatus.PAUSED.value,
                    'action': 'PAUSED_FUND_LIMIT',
                    'result': fund_check
                }
        
        return {
            'status': grid_state.status.value,
            'action': 'NORMAL',
            'result': {'message': '网格正常运行'}
        }




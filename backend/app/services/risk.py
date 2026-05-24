"""
风险管理服务 - 风险评估与安全阀

功能说明：
- AlertLevel：回撤预警等级（GREEN/YELLOW/ORANGE/RED）
- DrawdownCalculator：回撤计算与预警
- SafetyValveEngine：三大安全阀检查
- SmartInvestmentCalculator：智能定投计算

使用方法：
    # 计算回撤
    drawdown = DrawdownCalculator.calculate_equity_drawdown(current, peak)
    alert = DrawdownCalculator.check_drawdown_warning(drawdown)

    # 检查安全阀
    result = SafetyValveEngine.check_bubble_valve('510330.XSHG', 0.85, 95)

    # 计算智能定投
    amount = SmartInvestmentCalculator.calculate_adjusted_investment(7500, 0.35, '159915.XSHE')

    # 综合风险评估
    risk = calculate_portfolio_risk(current_value, peak_value)
"""

from decimal import Decimal
from typing import Dict, Optional
from enum import Enum
import logging

logger = logging.getLogger(__name__)


class AlertLevel(Enum):
    """
    回撤预警等级枚举

    基于账户回撤率设置预警等级：
    - GREEN: 正常，回撤 < 15%
    - YELLOW: 轻度警告，回撤 >= 15%
    - ORANGE: 中度警告，回撤 >= 25%
    - RED: 严重警告，回撤 >= 40%
    """
    GREEN = "GREEN"      # 正常
    YELLOW = "YELLOW"    # 轻度警告 (回撤15%)
    ORANGE = "ORANGE"    # 中度警告 (回撤25%)
    RED = "RED"          # 严重警告 (回撤40%)


class SafetyValveType(Enum):
    """
    三大安全阀类型

    用于应对极端市场情况的自动化风控机制：
    - BUBBLE_SELL: 泡沫止盈阀
    - FUNDAMENTAL_STOP: 基本面止损阀
    - LIQUIDITY_CUT: 流动性减仓阀
    """
    BUBBLE_SELL = "BUBBLE_SELL"      # 泡沫止盈阀
    FUNDAMENTAL_STOP = "FUNDAMENTAL_STOP"  # 基本面止损阀
    LIQUIDITY_CUT = "LIQUIDITY_CUT"  # 流动性减仓阀


class DrawdownCalculator:
    """
    回撤计算器

    功能：
    - 计算账户回撤率
    - 检查预警等级
    - 生成风险应对建议

    Usage:
        drawdown = DrawdownCalculator.calculate_equity_drawdown(5000, 6000)
        alert = DrawdownCalculator.check_drawdown_warning(drawdown)
        actions = DrawdownCalculator.get_risk_actions(alert, 5000)
    """
    
    # 回撤阈值
    THRESHOLDS = {
        AlertLevel.GREEN: Decimal('0.00'),
        AlertLevel.YELLOW: Decimal('0.15'),
        AlertLevel.ORANGE: Decimal('0.25'),
        AlertLevel.RED: Decimal('0.40'),
    }
    
    @staticmethod
    def calculate_equity_drawdown(current_value: Decimal, peak_value: Decimal) -> Decimal:
        """计算账户回撤率"""
        if peak_value <= 0:
            return Decimal('0')
        return (peak_value - current_value) / peak_value
    
    @staticmethod
    def check_drawdown_warning(drawdown_rate: Decimal) -> AlertLevel:
        """检查回撤预警等级"""
        if drawdown_rate >= DrawdownCalculator.THRESHOLDS[AlertLevel.RED]:
            return AlertLevel.RED
        elif drawdown_rate >= DrawdownCalculator.THRESHOLDS[AlertLevel.ORANGE]:
            return AlertLevel.ORANGE
        elif drawdown_rate >= DrawdownCalculator.THRESHOLDS[AlertLevel.YELLOW]:
            return AlertLevel.YELLOW
        return AlertLevel.GREEN
    
    @staticmethod
    def get_risk_actions(alert_level: AlertLevel, portfolio_value: Decimal) -> Dict:
        """根据预警等级获取风险应对措施"""
        actions = {
            AlertLevel.GREEN: {
                'action': '正常',
                'description': '市场正常运作，无需特殊操作',
                'invest_strategy': '常规定投'
            },
            AlertLevel.YELLOW: {
                'action': '关注',
                'description': '回撤超过15%，需要密切关注',
                'invest_strategy': '增加50%定投金额'
            },
            AlertLevel.ORANGE: {
                'action': '预警',
                'description': '回撤超过25%，考虑减仓高风险资产',
                'invest_strategy': '停止定投，考虑减仓'
            },
            AlertLevel.RED: {
                'action': '严重',
                'description': '回撤超过40%，启动全部风险控制',
                'invest_strategy': '全面止损，保留现金'
            }
        }
        return actions.get(alert_level, actions[AlertLevel.GREEN])


class SafetyValveEngine:
    """安全阀引擎 - 极端情况处理"""
    
    @staticmethod
    def check_bubble_valve(
        etf_code: str,
        price_change_from_rebalance: float,
        pe_ttm_percentile: float
    ) -> Dict:
        """
        泡沫止盈阀检查
        触发条件: 涨幅>80% 且 PE-TTM分位数>90%
        """
        triggered = price_change_from_rebalance > 0.8 and pe_ttm_percentile > 90
        
        return {
            'triggered': triggered,
            'type': SafetyValveType.BUBBLE_SELL.value,
            'etf_code': etf_code,
            'action': '阶梯式止盈: 将该ETF权重降至目标权重的75%',
            'reason': f'涨幅{price_change_from_rebalance:.1%}, PE分位数{pe_ttm_percentile}%'
        }
    
    @staticmethod
    def check_fundamental_stop_valve(
        etf_code: str,
        risk_factors: Dict
    ) -> Dict:
        """
        基本面止损阀检查
        触发条件: 标的资产面临无法交易的周期风险、指数编制规则重大变更、ETF规模持续萎缩
        """
        has_cycle_risk = risk_factors.get('cycle_risk', False)
        index_rule_change = risk_factors.get('index_rule_change', False)
        fund_size_risk = risk_factors.get('fund_size_risk', False)
        
        triggered = has_cycle_risk or index_rule_change or fund_size_risk
        
        reasons = []
        if has_cycle_risk:
            reasons.append('地缘政治/退市风险')
        if index_rule_change:
            reasons.append('指数编制规则重大变更')
        if fund_size_risk:
            reasons.append('ETF规模持续萎缩(<5000万)')
        
        return {
            'triggered': triggered,
            'type': SafetyValveType.FUNDAMENTAL_STOP.value,
            'etf_code': etf_code,
            'action': '无条件置换: 清空该ETF持仓，资金按剩余目标权重分配',
            'reason': ', '.join(reasons)
        }
    
    @staticmethod
    def check_liquidity_cut_valve(
        drawdown: float,
        low_volume_count: int,
        consecutive_days: int
    ) -> Dict:
        """
        流动性减仓阀检查
        触发条件: 回撤>40% 且 超过3只ETF成交量持续5日低于月均量20%，持续超过10个交易日
        """
        triggered = drawdown > 0.4 and low_volume_count > 3 and consecutive_days > 10
        
        return {
            'triggered': triggered,
            'type': SafetyValveType.LIQUIDITY_CUT.value,
            'action': '战略性减仓: 将整体权益仓位从90%降至70%',
            'reason': f'回撤{drawdown:.1%}, 低流动性ETF数量{low_volume_count}, 持续天数{consecutive_days}'
        }
    
    @staticmethod
    def check_all_valves(
        portfolio_data: Dict
    ) -> Dict:
        """检查所有安全阀"""
        results = []
        
        # 检查泡沫止盈阀
        bubble_result = SafetyValveEngine.check_bubble_valve(
            portfolio_data.get('etf_code', ''),
            portfolio_data.get('price_change', 0),
            portfolio_data.get('pe_ttm_percentile', 0)
        )
        results.append(bubble_result)
        
        # 检查基本面止损阀
        fund_result = SafetyValveEngine.check_fundamental_stop_valve(
            portfolio_data.get('etf_code', ''),
            portfolio_data.get('risk_factors', {})
        )
        results.append(fund_result)
        
        # 检查流动性减仓阀
        liq_result = SafetyValveEngine.check_liquidity_cut_valve(
            portfolio_data.get('drawdown', 0),
            portfolio_data.get('low_volume_count', 0),
            portfolio_data.get('consecutive_days', 0)
        )
        results.append(liq_result)
        
        return {
            'valves': results,
            'any_triggered': any(r['triggered'] for r in results),
            'priority_action': next((r for r in results if r['triggered']), None)
        }


class SmartInvestmentCalculator:
    """智能定投计算器"""
    
    @staticmethod
    def calculate_adjusted_investment(
        base_amount: Decimal,
        drawdown: float,
        etf_code: str = None
    ) -> Dict:
        """
        计算调整后的定投金额
        当159915或513100回撤超过30%时，定投金额上浮50%
        """
        adjusted_amount = base_amount
        reason = "常规定投"
        
        # 检查是否符合智能定投条件
        if etf_code in ['159915.XSHE', '513100.XSHG'] and drawdown > 0.3:
            adjusted_amount = base_amount * Decimal('1.5')
            reason = f"{etf_code}回撤{drawdown:.1%}>30%，定投上浮50%"
        
        return {
            'base_amount': float(base_amount),
            'adjusted_amount': float(adjusted_amount),
            'drawdown': drawdown,
            'etf_code': etf_code,
            'reason': reason
        }


def calculate_portfolio_risk(current_value: Decimal, peak_value: Decimal) -> Dict:
    """计算组合风险指标"""
    drawdown = DrawdownCalculator.calculate_equity_drawdown(current_value, peak_value)
    alert = DrawdownCalculator.check_drawdown_warning(drawdown)
    actions = DrawdownCalculator.get_risk_actions(alert, current_value)
    
    return {
        'drawdown_rate': float(drawdown),
        'alert_level': alert.value,
        'actions': actions,
        'risk_score': int(alert.value in ['RED', 'ORANGE']) * 50 + int(alert.value == 'YELLOW') * 25
    }
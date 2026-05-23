"""
风险管理服务
"""

from decimal import Decimal
from typing import Dict, Optional
from enum import Enum
import logging

logger = logging.getLogger(__name__)


class AlertLevel(Enum):
    """预警等级"""
    GREEN = "GREEN"      # 正常
    YELLOW = "YELLOW"    # 轻度警告 (回撤15%)
    ORANGE = "ORANGE"    # 中度警告 (回撤25%)
    RED = "RED"          # 严重警告 (回撤40%)


class DrawdownCalculator:
    """回撤计算器"""
    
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

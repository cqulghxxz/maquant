"""
信号引擎服务
"""

from enum import Enum
from typing import Dict, Optional
from datetime import datetime
import logging

logger = logging.getLogger(__name__)


class SignalLevel(Enum):
    """信号等级"""
    L1_OBSERVE = "L1"    # 观察
    L2_WATCH = "L2"      # 关注
    L3_ALERT = "L3"      # 预警
    L4_WARNING = "L4"    # 警告
    L5_CRITICAL = "L5"   # 紧急


class TriggerSource(Enum):
    """触发来源"""
    DAILY_CHECK = "DAILY_CHECK"
    REBALANCE_CHECK = "REBALANCE_CHECK"
    RISK_CHECK = "RISK_CHECK"
    MANUAL = "MANUAL"


class SignalDecisionEngine:
    """信号决策引擎"""
    
    @staticmethod
    def generate_signal(
        trigger: TriggerSource,
        data: Dict
    ) -> Dict:
        """生成交易信号"""
        signal_level = SignalLevel.L1_OBSERVE
        message = "市场正常运作"
        
        # 基于不同触发源生成信号
        if trigger == TriggerSource.DAILY_CHECK:
            signal_level, message = SignalDecisionEngine._analyze_daily(data)
        elif trigger == TriggerSource.REBALANCE_CHECK:
            signal_level, message = SignalDecisionEngine._analyze_rebalance(data)
        elif trigger == TriggerSource.RISK_CHECK:
            signal_level, message = SignalDecisionEngine._analyze_risk(data)
        
        return {
            'level': signal_level.value,
            'message': message,
            'trigger': trigger.value,
            'timestamp': datetime.now().isoformat(),
            'data': data,
        }
    
    @staticmethod
    def _analyze_daily(data: Dict) -> tuple:
        """日终分析"""
        drawdown = data.get('drawdown', 0)
        
        if drawdown > 0.25:
            return SignalLevel.L4_WARNING, f"回撤{drawdown:.1%}，建议减仓"
        elif drawdown > 0.15:
            return SignalLevel.L3_ALERT, f"回撤{drawdown:.1%}，关注风险"
        return SignalLevel.L1_OBSERVE, "市场正常"
    
    @staticmethod
    def _analyze_rebalance(data: Dict) -> tuple:
        """再平衡分析"""
        need_rebalance = data.get('need_rebalance', False)
        
        if need_rebalance:
            return SignalLevel.L2_WATCH, "需要再平衡操作"
        return SignalLevel.L1_OBSERVE, "无需操作"
    
    @staticmethod
    def _analyze_risk(data: Dict) -> tuple:
        """风险分析"""
        alert = data.get('alert_level', 'GREEN')
        
        if alert == 'RED':
            return SignalLevel.L5_CRITICAL, "严重风险警告"
        elif alert == 'ORANGE':
            return SignalLevel.L4_WARNING, "风险预警"
        elif alert == 'YELLOW':
            return SignalLevel.L3_ALERT, "关注风险"
        return SignalLevel.L1_OBSERVE, "风险可控"


def generate_daily_signal(portfolio_data: Dict) -> Dict:
    """生成日终信号"""
    return SignalDecisionEngine.generate_signal(TriggerSource.DAILY_CHECK, portfolio_data)


def generate_rebalance_signal(rebalance_data: Dict) -> Dict:
    """生成再平衡信号"""
    return SignalDecisionEngine.generate_signal(TriggerSource.REBALANCE_CHECK, rebalance_data)

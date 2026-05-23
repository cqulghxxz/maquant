"""
信号引擎服务
"""

from enum import Enum
from typing import Dict, Optional
from datetime import datetime
import logging

logger = logging.getLogger(__name__)


class SignalLevel(Enum):
    """信号等级 - 按紧急性与强制性排序"""
    L5_CRITICAL = "L5"    # 紧急动用本金信号 (最高优先级)
    L4_WARNING = "L4"     # 极端情况安全阀信号 (泡沫止盈/基本面止损/流动性减仓)
    L3_ALERT = "L3"       # 阈值再平衡信号 (资产权重突破容忍区间)
    L2_WATCH = "L2"       # 定时再平衡信号 (年度/季度再平衡)
    L1_OBSERVE = "L1"     # 回撤预警信号 (提示级，无需直接操作)


class TriggerSource(Enum):
    """触发来源"""
    DAILY_CHECK = "DAILY_CHECK"
    REBALANCE_CHECK = "REBALANCE_CHECK"
    RISK_CHECK = "RISK_CHECK"
    SAFETY_VALVE = "SAFETY_VALVE"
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
        elif trigger == TriggerSource.SAFETY_VALVE:
            signal_level, message = SignalDecisionEngine._analyze_safety_valve(data)
        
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
            return SignalLevel.L1_OBSERVE, f"回撤{drawdown:.1%}，进入橙色预警区域"
        elif drawdown > 0.15:
            return SignalLevel.L1_OBSERVE, f"回撤{drawdown:.1%}，进入黄色预警区域"
        return SignalLevel.L1_OBSERVE, "市场正常"
    
    @staticmethod
    def _analyze_rebalance(data: Dict) -> tuple:
        """再平衡分析"""
        need_rebalance = data.get('need_rebalance', False)
        rebalance_type = data.get('rebalance_type', '')
        
        if need_rebalance:
            if rebalance_type == 'THRESHOLD':
                return SignalLevel.L3_ALERT, f"阈值再平衡: {data.get('etf_code', '')}突破容忍区间"
            elif rebalance_type == 'ANNUAL':
                return SignalLevel.L2_WATCH, "年度再平衡: 执行系统性复位"
            elif rebalance_type == 'QUARTERLY':
                return SignalLevel.L2_WATCH, "季度再平衡: 执行日常维护"
        return SignalLevel.L1_OBSERVE, "无需操作"
    
    @staticmethod
    def _analyze_risk(data: Dict) -> tuple:
        """风险分析"""
        alert = data.get('alert_level', 'GREEN')
        
        if alert == 'RED':
            return SignalLevel.L4_WARNING, "严重风险警告: 回撤超过40%"
        elif alert == 'ORANGE':
            return SignalLevel.L4_WARNING, "风险预警: 回撤超过25%"
        elif alert == 'YELLOW':
            return SignalLevel.L1_OBSERVE, "关注风险: 回撤超过15%"
        return SignalLevel.L1_OBSERVE, "风险可控"
    
    @staticmethod
    def _analyze_safety_valve(data: Dict) -> tuple:
        """安全阀分析"""
        valve_type = data.get('valve_type', '')
        
        if valve_type == 'BUBBLE_SELL':
            return SignalLevel.L4_WARNING, f"泡沫止盈阀触发: {data.get('etf_code', '')}"
        elif valve_type == 'FUNDAMENTAL_STOP':
            return SignalLevel.L4_WARNING, f"基本面止损阀触发: {data.get('etf_code', '')}"
        elif valve_type == 'LIQUIDITY_CUT':
            return SignalLevel.L4_WARNING, "流动性减仓阀触发"
        return SignalLevel.L1_OBSERVE, "安全阀未触发"
    
    @staticmethod
    def resolve_conflict(signals: list) -> Dict:
        """
        信号冲突处理 - 根据信号等级法典裁决
        高等级优先原则: L5 > L4 > L3 > L2 > L1
        风控优先原则: 同等级时，控制风险的信号优先于追求收益的信号
        """
        if not signals:
            return None
        
        # 按信号等级优先级排序 (等级数值越小优先级越高)
        priority_order = [SignalLevel.L5_CRITICAL, SignalLevel.L4_WARNING, 
                         SignalLevel.L3_ALERT, SignalLevel.L2_WATCH, SignalLevel.L1_OBSERVE]
        
        # 找到最高优先级的信号
        for level in priority_order:
            matching = [s for s in signals if s.get('level') == level.value]
            if matching:
                # 同等级时，风控信号优先
                risk_signals = [s for s in matching if s.get('trigger') in ['SAFETY_VALVE', 'RISK_CHECK']]
                if risk_signals:
                    return risk_signals[0]
                return matching[0]
        
        return signals[0]


class SignalConflictResolver:
    """信号冲突处理器"""
    
    @staticmethod
    def handle_grid_vs_main(grid_signal: Dict, main_signal: Dict) -> Dict:
        """
        网格策略 vs 主系统信号冲突处理
        主系统信号(L1-L4)绝对优先，立即暂停网格策略
        """
        if not main_signal:
            return grid_signal
        
        main_level = main_signal.get('level', 'L1')
        level_order = {'L5': 5, 'L4': 4, 'L3': 3, 'L2': 2, 'L1': 1}
        
        # L5-L4信号: 立即终止网格
        if level_order.get(main_level, 1) >= 4:
            return {
                'action': 'TERMINATE_GRID',
                'reason': f"主系统{main_level}信号触发，终止网格策略",
                'main_signal': main_signal
            }
        
        # L3-L2信号: 暂停网格并合并资产
        if level_order.get(main_level, 1) >= 2:
            return {
                'action': 'PAUSE_AND_MERGE',
                'reason': f"主系统{main_level}信号触发，暂停网格并合并资产",
                'main_signal': main_signal
            }
        
        return grid_signal
    
    @staticmethod
    def handle_rebalance_conflicts(rebalance_signals: list) -> Dict:
        """
        再平衡信号冲突处理
        L3(阈值) > L4(安全阀) > L2(定时)
        """
        if not rebalance_signals:
            return {'action': 'NONE', 'reason': '无信号'}
        
        # 按优先级排序
        priority = {'L4': 3, 'L3': 2, 'L2': 1}
        
        # 找到最高优先级信号
        sorted_signals = sorted(rebalance_signals, 
                              key=lambda x: priority.get(x.get('level'), 0), 
                              reverse=True)
        
        top_signal = sorted_signals[0]
        level = top_signal.get('level')
        
        if level == 'L4':
            return {
                'action': 'EXECUTE_SAFETY_VALVE',
                'reason': '执行安全阀操作',
                'signal': top_signal
            }
        elif level == 'L3':
            return {
                'action': 'EXECUTE_THRESHOLD_REBALANCE',
                'reason': '执行阈值再平衡',
                'signal': top_signal
            }
        elif level == 'L2':
            return {
                'action': 'EXECUTE_SCHEDULED_REBALANCE',
                'reason': '执行定时再平衡',
                'signal': top_signal
            }
        
        return {'action': 'NONE', 'reason': '无需操作'}


def generate_daily_signal(portfolio_data: Dict) -> Dict:
    """生成日终信号"""
    return SignalDecisionEngine.generate_signal(TriggerSource.DAILY_CHECK, portfolio_data)


def generate_rebalance_signal(rebalance_data: Dict) -> Dict:
    """生成再平衡信号"""
    return SignalDecisionEngine.generate_signal(TriggerSource.REBALANCE_CHECK, rebalance_data)


def generate_safety_valve_signal(valve_data: Dict) -> Dict:
    """生成安全阀信号"""
    return SignalDecisionEngine.generate_signal(TriggerSource.SAFETY_VALVE, valve_data)
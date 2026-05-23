#!/usr/bin/env python3
"""
信号引擎检查器
"""


def check_signal():
    """
    检查信号引擎
    
    Returns:
        dict: {
            'success': bool,
            'data': dict,
            'message': str
        }
    """
    try:
        from app.services.signal import SignalDecisionEngine, TriggerSource
        
        level_info = [
            ('L5', '紧急动用本金', '最高优先级，暂停一切操作'),
            ('L4', '极端情况安全阀', '泡沫止盈/止损/流动性减仓'),
            ('L3', '阈值再平衡', '资产权重突破容忍区间'),
            ('L2', '定时再平衡', '年度/季度再平衡'),
            ('L1', '回撤预警', '提示级，无需直接操作'),
        ]
        
        sig_rebalance = SignalDecisionEngine.generate_signal(
            TriggerSource.REBALANCE_CHECK,
            {'need_rebalance': True, 'etf_code': '510330.XSHG', 'rebalance_type': 'THRESHOLD'}
        )
        
        sig_risk = SignalDecisionEngine.generate_signal(
            TriggerSource.DAILY_CHECK,
            {'drawdown': 0.30, 'portfolio_value': 5000}
        )
        
        sig_valve = SignalDecisionEngine.generate_signal(
            TriggerSource.SAFETY_VALVE,
            {'valve_type': 'BUBBLE_SELL', 'etf_code': '513100.XSHG'}
        )
        
        signals = [
            {'level': 'L2', 'message': '季度再平衡', 'trigger': 'REBALANCE_CHECK'},
            {'level': 'L4', 'message': '泡沫止盈阀触发', 'trigger': 'SAFETY_VALVE'},
            {'level': 'L3', 'message': '阈值再平衡', 'trigger': 'REBALANCE_CHECK'},
        ]
        
        resolved = SignalDecisionEngine.resolve_conflict(signals)
        
        return {
            'success': True,
            'data': {
                'levels': level_info,
                'signals': [sig_rebalance, sig_risk, sig_valve],
                'conflict_resolution': resolved
            },
            'message': '信号引擎检查完成'
        }
        
    except Exception as e:
        return {
            'success': False,
            'data': {},
            'message': f'信号引擎检查失败: {e}'
        }

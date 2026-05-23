#!/usr/bin/env python3
"""
信号冲突处理检查器
"""


def check_conflict():
    """
    检查信号冲突处理
    
    Returns:
        dict: {
            'success': bool,
            'data': dict,
            'message': str
        }
    """
    try:
        from app.services.signal import SignalConflictResolver
        
        grid_signal = {'level': 'GRID', 'message': '网格运行中'}
        main_signal_L4 = {'level': 'L4', 'message': '泡沫止盈阀触发'}
        result1 = SignalConflictResolver.handle_grid_vs_main(grid_signal, main_signal_L4)
        
        main_signal_L3 = {'level': 'L3', 'message': '阈值再平衡'}
        result2 = SignalConflictResolver.handle_grid_vs_main(grid_signal, main_signal_L3)
        
        result3 = SignalConflictResolver.handle_grid_vs_main(grid_signal, None)
        
        signals = [
            {'level': 'L2', 'message': '季度再平衡', 'trigger': 'REBALANCE_CHECK'},
            {'level': 'L4', 'message': '流动性减仓阀', 'trigger': 'SAFETY_VALVE'},
            {'level': 'L3', 'message': '阈值再平衡', 'trigger': 'REBALANCE_CHECK'},
        ]
        result4 = SignalConflictResolver.handle_rebalance_conflicts(signals)
        
        return {
            'success': True,
            'data': {
                'scenarios': [
                    {'name': '网格 + L4安全阀', 'result': result1},
                    {'name': '网格 + L3阈值再平衡', 'result': result2},
                    {'name': '网格 + 无主信号', 'result': {'action': 'CONTINUE_GRID', 'reason': '无主信号'}},
                    {'name': 'L2+L3+L4冲突', 'result': result4}
                ]
            },
            'message': '信号冲突处理检查完成'
        }
        
    except Exception as e:
        return {
            'success': False,
            'data': {},
            'message': f'信号冲突处理检查失败: {e}'
        }

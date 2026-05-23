#!/usr/bin/env python3
"""
日终监控检查器
"""

from datetime import date, datetime


def check_monitor():
    """
    检查日终监控
    
    Returns:
        dict: {
            'success': bool,
            'data': dict,
            'message': str
        }
    """
    try:
        today = date.today()
        current_time = datetime.now()
        
        is_check_time = current_time.hour >= 15 and current_time.minute >= 30
        quarter = (today.month - 1) // 3 + 1
        
        rebalance_dates = ['12-30', '04-01', '07-01', '10-01']
        today_str = today.strftime('%m-%d')
        is_rebalance_day = today_str in rebalance_dates
        
        return {
            'success': True,
            'data': {
                'today': today.isoformat(),
                'current_time': current_time.strftime('%H:%M'),
                'is_check_time': is_check_time,
                'quarter': quarter,
                'rebalance_dates': rebalance_dates,
                'is_rebalance_day': is_rebalance_day
            },
            'message': '日终监控检查完成'
        }
        
    except Exception as e:
        return {
            'success': False,
            'data': {},
            'message': f'日终监控检查失败: {e}'
        }

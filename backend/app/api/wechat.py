#!/usr/bin/env python3
"""
微信推送检查器
"""


def check_wechat():
    """
    检查微信推送
    
    Returns:
        dict: {
            'success': bool,
            'data': dict,
            'message': str
        }
    """
    try:
        from app.services.grid import WeChatPusher, MessageType
        
        pusher = WeChatPusher()
        
        r1 = pusher.push_message(MessageType.OBSERVE, {'message': '市场正常运作'})
        r2 = pusher.push_risk_warning('YELLOW', 0.15)
        r3 = pusher.push_rebalance_signal({'level': 'L3', 'message': '阈值再平衡'})
        
        return {
            'success': True,
            'data': {
                'enabled': pusher.enabled,
                'test_results': [
                    {'type': 'OBSERVE', 'success': r1},
                    {'type': 'RISK_WARNING', 'success': r2},
                    {'type': 'REBALANCE', 'success': r3}
                ]
            },
            'message': '微信推送检查完成'
        }
        
    except Exception as e:
        return {
            'success': False,
            'data': {},
            'message': f'微信推送检查失败: {e}'
        }

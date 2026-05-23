#!/usr/bin/env python3
"""
前端页面检查器
"""


def get_frontend():
    """
    获取前端页面信息
    
    Returns:
        dict: {
            'success': bool,
            'data': dict,
            'message': str
        }
    """
    try:
        pages = [
            {"name": "Dashboard", "desc": "系统总览", "path": "/"},
            {"name": "Portfolio", "desc": "组合管理", "path": "/portfolio"},
            {"name": "RiskView", "desc": "风险管理", "path": "/risk"},
            {"name": "RebalanceView", "desc": "再平衡", "path": "/rebalance"},
            {"name": "GridView", "desc": "网格策略", "path": "/grid"},
            {"name": "SignalView", "desc": "信号引擎", "path": "/signal"},
            {"name": "Settings", "desc": "系统设置", "path": "/settings"},
        ]
        
        return {
            'success': True,
            'data': {
                'pages': pages,
                'base_url': 'http://localhost:80'
            },
            'message': '前端页面信息获取完成'
        }
        
    except Exception as e:
        return {
            'success': False,
            'data': {},
            'message': f'前端页面获取失败: {e}'
        }

#!/usr/bin/env python3
"""
价格服务检查器
"""

import traceback


def check_price():
    """
    检查价格服务
    
    Returns:
        dict: {
            'success': bool,
            'data': dict,
            'message': str
        }
    """
    try:
        from app.services.portfolio import fetch_realtime_price_akshare, price_service
        from app.services.config import StrategicConfig
        
        config = StrategicConfig()
        etf_codes = [a.etf_code for a in config.get_strategic_assets()]
        
        prices = []
        for code in etf_codes:
            price, change, percent = fetch_realtime_price_akshare(code)
            prices.append({
                'etf_code': code,
                'price': price,
                'change': change,
                'percent': percent
            })
        
        # 测试缓存
        cached_price, _, _ = price_service.get_etf_price('510330.XSHG')
        
        return {
            'success': True,
            'data': {
                'etfs': prices,
                'cache_hit': cached_price
            },
            'message': '价格服务检查完成'
        }
        
    except Exception as e:
        return {
            'success': False,
            'data': {},
            'message': f'价格服务检查失败: {e}'
        }

#!/usr/bin/env python3
"""
性能检查器
"""

import time


def check_performance():
    """
    检查性能
    
    Returns:
        dict: {
            'success': bool,
            'data': dict,
            'message': str
        }
    """
    try:
        from app.services.portfolio import price_service
        from app.services.config import StrategicConfig
        
        config = StrategicConfig()
        etf_codes = [a.etf_code for a in config.get_strategic_assets()]
        
        total_time = 0.0
        total_calls = 0
        iterations = 3
        
        iteration_times = []
        for i in range(iterations):
            start_time = time.time()
            _ = price_service.get_all_prices_batch(etf_codes)
            elapsed = time.time() - start_time
            
            total_time += elapsed
            total_calls += len(etf_codes)
            iteration_times.append(elapsed)
        
        avg_time = total_time / iterations
        avg_per_call = total_time / total_calls * 1000
        
        return {
            'success': True,
            'data': {
                'etf_count': len(etf_codes),
                'iteration_times': iteration_times,
                'total_time': total_time,
                'avg_time': avg_time,
                'avg_per_call_ms': avg_per_call,
                'total_calls': total_calls
            },
            'message': '性能检查完成'
        }
        
    except Exception as e:
        return {
            'success': False,
            'data': {},
            'message': f'性能检查失败: {e}'
        }

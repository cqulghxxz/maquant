#!/usr/bin/env python3
"""
再平衡引擎检查器
"""


def check_rebalancing():
    """
    检查再平衡功能
    
    Returns:
        dict: {
            'success': bool,
            'data': dict,
            'message': str
        }
    """
    try:
        from decimal import Decimal
        from app.services.rebalancing import RebalancingCalculator
        
        holdings = [
            {'etf_code': '510330.XSHG', 'quantity': 476, 'price': Decimal('4.20'), 'current_value': Decimal('2000')},
            {'etf_code': '159915.XSHE', 'quantity': 333, 'price': Decimal('1.50'), 'current_value': Decimal('500')},
            {'etf_code': '510500.XSHG', 'quantity': 238, 'price': Decimal('2.10'), 'current_value': Decimal('500')},
            {'etf_code': '513100.XSHG', 'quantity': 166, 'price': Decimal('6.00'), 'current_value': Decimal('1000')},
            {'etf_code': '513500.XSHG', 'quantity': 285, 'price': Decimal('3.50'), 'current_value': Decimal('1000')},
            {'etf_code': '511260.XSHG', 'quantity': 1000, 'price': Decimal('1.00'), 'current_value': Decimal('1000')},
        ]
        cash = Decimal('5000')
        
        threshold_orders = RebalancingCalculator.calculate_rebalancing_orders(holdings, cash, Decimal('0'), 'THRESHOLD')
        annual_orders = RebalancingCalculator.calculate_rebalancing_orders(holdings, cash, Decimal('7500'), 'ANNUAL')
        tilt_result = RebalancingCalculator.calculate_quarterly_rebalance(holdings, cash, Decimal('7500'), grid_enabled=True)
        
        return {
            'success': True,
            'data': {
                'holdings': holdings,
                'cash': float(cash),
                'threshold_orders': [dict(o) for o in threshold_orders],
                'annual_orders': [dict(o) for o in annual_orders],
                'tilt_allocation': tilt_result
            },
            'message': '再平衡检查完成'
        }
        
    except Exception as e:
        return {
            'success': False,
            'data': {},
            'message': f'再平衡检查失败: {e}'
        }

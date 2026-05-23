#!/usr/bin/env python3
"""
网格策略检查器
"""


def check_grid():
    """
    检查网格策略
    
    Returns:
        dict: {
            'success': bool,
            'data': dict,
            'message': str
        }
    """
    try:
        from app.services.grid import GridStrategyEngine, GridConfig, GridState
        from app.services.rebalancing import RebalancingCalculator
        from decimal import Decimal
        
        state = GridState('510330.XSHG', 4.0)
        
        test_cases = [
            {'etf_code': '510330.XSHG', 'current_price': 3.2, 'reference_price': 4.0},
            {'etf_code': '510330.XSHG', 'current_price': 4.8, 'reference_price': 4.0},
            {'etf_code': '510330.XSHG', 'current_price': 3.4, 'reference_price': 4.0},
        ]
        
        breakage_tests = []
        for tc in test_cases:
            change = (tc['current_price'] - tc['reference_price']) / tc['reference_price']
            broken = GridStrategyEngine.check_breakage(tc)
            breakage_tests.append({
                'etf_code': tc['etf_code'],
                'current_price': tc['current_price'],
                'reference_price': tc['reference_price'],
                'change': change,
                'broken': broken
            })
        
        holdings = [
            {'etf_code': '510330.XSHG', 'current_value': Decimal('18000'), 'current_weight': 0.18},
            {'etf_code': '159915.XSHE', 'current_value': Decimal('15000'), 'current_weight': 0.15},
            {'etf_code': '510500.XSHG', 'current_value': Decimal('16000'), 'current_weight': 0.16},
            {'etf_code': '513100.XSHG', 'current_value': Decimal('19000'), 'current_weight': 0.19},
            {'etf_code': '513500.XSHG', 'current_value': Decimal('17000'), 'current_weight': 0.17},
            {'etf_code': '511260.XSHG', 'current_value': Decimal('15000'), 'current_weight': 0.15},
        ]
        total_value = sum(h['current_value'] for h in holdings)
        
        tilt_result = RebalancingCalculator.calculate_tilt_allocation(
            holdings, Decimal('0'), Decimal('7500'), grid_enabled=True
        )
        
        return {
            'success': True,
            'data': {
                'config': {
                    'grid_count': GridConfig.GRID_COUNT,
                    'price_range': float(GridConfig.PRICE_RANGE),
                    'broken_threshold': float(GridConfig.BROKEN_THRESHOLD)
                },
                'state': {
                    'etf_code': state.etf_code,
                    'reference_price': state.reference_price,
                    'status': state.status.value
                },
                'breakage_tests': breakage_tests,
                'target_selection': {
                    'total_value': float(total_value),
                    'grid_cap': float(total_value * Decimal('0.05')),
                    'investment_amount': 7500,
                    'grid_available': 7500 <= float(total_value * Decimal('0.05')),
                    'deviation_champion': tilt_result['deviation_champion']['etf_code'],
                    'grid_target': tilt_result['grid_target']
                }
            },
            'message': '网格策略检查完成'
        }
        
    except Exception as e:
        return {
            'success': False,
            'data': {},
            'message': f'网格策略检查失败: {e}'
        }

#!/usr/bin/env python3
"""
风险管理检查器
"""


def check_risk():
    """
    检查风险管理功能
    
    Returns:
        dict: {
            'success': bool,
            'data': dict,
            'message': str
        }
    """
    try:
        from decimal import Decimal
        from app.services.risk import DrawdownCalculator, SafetyValveEngine, SmartInvestmentCalculator, AlertLevel
        
        drawdown_tests = []
        test_cases = [
            (5000, 6000),
            (4800, 6000),
            (4500, 6000),
            (3500, 6000),
        ]
        
        for current, peak in test_cases:
            drawdown = DrawdownCalculator.calculate_equity_drawdown(Decimal(str(current)), Decimal(str(peak)))
            alert = DrawdownCalculator.check_drawdown_warning(drawdown)
            drawdown_tests.append({
                'current': current,
                'peak': peak,
                'drawdown': float(drawdown),
                'alert_level': alert.value
            })
        
        bubble_test1 = SafetyValveEngine.check_bubble_valve('513100.XSHG', 0.85, 95)
        bubble_test2 = SafetyValveEngine.check_bubble_valve('510330.XSHG', 0.75, 85)
        
        fund_test1 = SafetyValveEngine.check_fundamental_stop_valve('159915.XSHE', {'cycle_risk': True})
        fund_test2 = SafetyValveEngine.check_fundamental_stop_valve('510330.XSHG', {'index_rule_change': False})
        
        liq_test1 = SafetyValveEngine.check_liquidity_cut_valve(0.42, 4, 12)
        liq_test2 = SafetyValveEngine.check_liquidity_cut_valve(0.35, 2, 8)
        
        smart_test1 = SmartInvestmentCalculator.calculate_adjusted_investment(Decimal('7500'), 0.35, '159915.XSHE')
        smart_test2 = SmartInvestmentCalculator.calculate_adjusted_investment(Decimal('7500'), 0.25, '510330.XSHG')
        smart_test3 = SmartInvestmentCalculator.calculate_adjusted_investment(Decimal('7500'), 0.32, '513100.XSHG')
        
        return {
            'success': True,
            'data': {
                'drawdown_tests': drawdown_tests,
                'safety_valves': {
                    'bubble': [bubble_test1, bubble_test2],
                    'fundamental': [fund_test1, fund_test2],
                    'liquidity': [liq_test1, liq_test2]
                },
                'smart_investment': [smart_test1, smart_test2, smart_test3]
            },
            'message': '风险管理检查完成'
        }
        
    except Exception as e:
        return {
            'success': False,
            'data': {},
            'message': f'风险管理检查失败: {e}'
        }

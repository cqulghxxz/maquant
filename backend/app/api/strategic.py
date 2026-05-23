#!/usr/bin/env python3
"""
战略配置检查器
"""

import traceback
from decimal import Decimal


def get_strategic():
    """
    获取战略配置信息
    
    Returns:
        dict: {
            'success': bool,
            'data': dict,
            'message': str
        }
    """
    try:
        from app.services.config import StrategicConfig, ETFCategory
        
        config = StrategicConfig()
        assets = config.get_strategic_assets()
        tolerance = config.calculate_dynamic_tolerance()
        
        asset_list = []
        for a in assets:
            t = tolerance.get(a.etf_code, {})
            dev = t.get('deviation', a.target_weight * Decimal('0.1'))
            asset_list.append({
                'etf_code': a.etf_code,
                'etf_name': a.etf_name,
                'target_weight': float(a.target_weight),
                'volatility': float(a.volatility),
                'tolerance_min': float(a.target_weight - dev),
                'tolerance_max': float(a.target_weight + dev),
                'asset_category': a.asset_category.value
            })
        
        equity = [a for a in assets if a.asset_category != ETFCategory.BOND_CASH]
        china_assets = [a for a in assets if a.asset_category in [ETFCategory.CHINA_A, ETFCategory.CHINA_GROWTH]]
        us_assets = [a for a in assets if a.asset_category in [ETFCategory.US_TECH, ETFCategory.US_BROAD]]
        
        china_weight = sum(a.target_weight for a in china_assets)
        us_weight = sum(a.target_weight for a in us_assets)
        bond_weight = sum(a.target_weight for a in assets if a.asset_category == ETFCategory.BOND_CASH)
        
        return {
            'success': True,
            'data': {
                'assets': asset_list,
                'stats': {
                    'china_weight': float(china_weight),
                    'us_weight': float(us_weight),
                    'bond_weight': float(bond_weight),
                    'k_factor': config.K_FACTOR,
                    'equity_count': len(equity)
                }
            },
            'message': '战略配置获取完成'
        }
        
    except Exception as e:
        return {
            'success': False,
            'data': {},
            'message': f'战略配置获取失败: {e}'
        }

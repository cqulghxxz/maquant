#!/usr/bin/env python3
"""
数据库检查器 - 验证数据库连接和数据完整性
"""

import traceback
from decimal import Decimal


def check_database():
    """
    检查数据库连接和数据完整性
    
    Returns:
        dict: {
            'success': bool,
            'data': dict,
            'message': str
        }
    """
    try:
        import pymysql
        from ..services.database import DB_CONFIG
        
        result = {
            'success': True,
            'data': {},
            'message': ''
        }
        
        # 测试数据库连接
        conn = pymysql.connect(
            host=DB_CONFIG['host'],
            port=DB_CONFIG['port'],
            user=DB_CONFIG['user'],
            password=DB_CONFIG['password'],
            database=DB_CONFIG['database'],
            charset=DB_CONFIG['charset']
        )
        
        result['data']['connection'] = {
            'host': DB_CONFIG['host'],
            'port': DB_CONFIG['port'],
            'database': DB_CONFIG['database'],
            'connected': True
        }
        
        cursor = conn.cursor(pymysql.cursors.DictCursor)
        
        # 1. ETF基础数据
        cursor.execute("SELECT COUNT(*) as count FROM etfs")
        etf_count = cursor.fetchone()['count']
        cursor.execute("SELECT etf_code, etf_name, asset_class FROM etfs ORDER BY id")
        etfs = cursor.fetchall()
        result['data']['etfs'] = {
            'count': etf_count,
            'list': [dict(e) for e in etfs]
        }
        
        # 2. 投资组合数据
        cursor.execute("SELECT name, initial_capital, current_total_assets, cash_balance FROM portfolios")
        portfolio = cursor.fetchone()
        if portfolio:
            result['data']['portfolio'] = {
                'name': portfolio['name'],
                'initial_capital': float(portfolio['initial_capital']),
                'current_total_assets': float(portfolio['current_total_assets']),
                'cash_balance': float(portfolio['cash_balance'])
            }
        
        # 3. 持仓数据
        cursor.execute("""
            SELECT h.*, e.etf_code, e.etf_name 
            FROM holdings h 
            JOIN etfs e ON h.etf_id = e.id 
            WHERE h.portfolio_id = 1
            ORDER BY h.weight_deviation DESC
        """)
        holdings = cursor.fetchall()
        result['data']['holdings'] = {
            'count': len(holdings),
            'list': [dict(h) for h in holdings]
        }
        
        # 4. 战略配置
        cursor.execute("""
            SELECT sc.*, e.etf_code 
            FROM strategic_configs sc 
            JOIN etfs e ON sc.etf_id = e.id 
            WHERE sc.portfolio_id = 1
            ORDER BY sc.target_weight DESC
        """)
        configs = cursor.fetchall()
        result['data']['strategic_configs'] = {
            'count': len(configs),
            'list': [dict(c) for c in configs]
        }
        
        # 5. 网格策略
        cursor.execute("""
            SELECT gs.*, e.etf_code, e.etf_name 
            FROM grid_strategies gs 
            JOIN etfs e ON gs.etf_id = e.id 
            WHERE gs.portfolio_id = 1
        """)
        grids = cursor.fetchone()
        if grids:
            import json
            params = json.loads(grids['grid_params'])
            result['data']['grid_strategy'] = {
                'strategy_name': grids['strategy_name'],
                'etf_code': grids['etf_code'],
                'etf_name': grids['etf_name'],
                'status': grids['status'],
                'grid_count': params.get('grid_count'),
                'price_range': params.get('price_range')
            }
        
        # 6. 风险事件
        cursor.execute("SELECT COUNT(*) as count FROM risk_events WHERE portfolio_id = 1")
        risk_count = cursor.fetchone()['count']
        cursor.execute("SELECT COUNT(*) as count FROM drawdown_records WHERE portfolio_id = 1")
        drawdown_count = cursor.fetchone()['count']
        result['data']['risk'] = {
            'risk_events_count': risk_count,
            'drawdown_records_count': drawdown_count
        }
        
        # 7. 再平衡规则
        cursor.execute("SELECT rule_type, rule_name, is_active FROM rebalancing_rules WHERE portfolio_id = 1")
        rules = cursor.fetchall()
        result['data']['rebalancing_rules'] = {
            'count': len(rules),
            'list': [dict(r) for r in rules]
        }
        
        cursor.close()
        conn.close()
        
        result['message'] = '数据库检查完成'
        return result
        
    except ImportError as e:
        return {
            'success': False,
            'data': {},
            'message': f'缺少pymysql库: {e}'
        }
    except Exception as e:
        return {
            'success': False,
            'data': {},
            'message': f'数据库检查失败: {e}'
        }

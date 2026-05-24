#!/usr/bin/env python3
"""
测试数据库修复是否生效
"""
import sys
import os
import mysql.connector
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

def get_db_connection():
    """直接获取数据库连接"""
    config = {
        'host': os.getenv('DB_HOST', 'localhost'),
        'port': int(os.getenv('DB_PORT', 3306)),
        'user': os.getenv('DB_USER'),
        'password': os.getenv('DB_PASSWORD'),
        'database': os.getenv('DB_NAME'),
        'charset': 'utf8mb4',
        'collation': 'utf8mb4_unicode_ci'
    }
    
    return mysql.connector.connect(**config)

def test_etfs_table():
    """测试etfs表是否有新增的价格字段"""
    print("=" * 60)
    print("测试1: 检查etfs表的价格字段")
    print("=" * 60)
    
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("DESCRIBE etfs")
        columns = [row['Field'] for row in cursor.fetchall()]
        
        required_fields = ['current_price', 'price_change', 'change_percent', 'last_price_update']
        missing = [f for f in required_fields if f not in columns]
        
        if missing:
            print(f"❌ 缺少字段: {missing}")
            return False
        
        print("✅ 所有价格字段都存在")
        
        # 查询价格数据
        cursor.execute("SELECT etf_code, etf_name, current_price FROM etfs")
        etfs = cursor.fetchall()
        
        print("\nETF价格数据:")
        for etf in etfs:
            status = "✅" if etf['current_price'] is not None else "⚠️"
            print(f"  {status} {etf['etf_code']} - {etf['etf_name']}: {etf['current_price']}")
        
        cursor.close()
        conn.close()
        return True
    
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_strategic_configs():
    """测试strategic_configs表是否正常"""
    print("\n" + "=" * 60)
    print("测试2: 检查strategic_configs表的数据")
    print("=" * 60)
    
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        
        cursor.execute("""
            SELECT e.etf_code, e.etf_name, sc.target_weight
            FROM strategic_configs sc
            JOIN etfs e ON sc.etf_id = e.id
            WHERE sc.portfolio_id = 1
        """)
        
        results = cursor.fetchall()
        
        print(f"✅ 成功加载 {len(results)} 个战略配置")
        for row in results:
            print(f"  - {row['etf_code']}: {row['etf_name']}, 目标权重 {row['target_weight']}")
        
        cursor.close()
        conn.close()
        return True
    
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_portfolios_and_holdings():
    """测试portfolios和holdings表是否正常"""
    print("\n" + "=" * 60)
    print("测试3: 检查portfolios和holdings表")
    print("=" * 60)
    
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        
        # 查询portfolios表
        cursor.execute("SELECT id, name, current_total_assets FROM portfolios WHERE id = 1")
        portfolio = cursor.fetchone()
        
        print(f"\n组合信息:")
        print(f"  - ID: {portfolio['id']}")
        print(f"  - 名称: {portfolio['name']}")
        print(f"  - 当前资产: {portfolio['current_total_assets']}")
        
        # 测试计算总市值
        cursor.execute("""
            SELECT COALESCE(SUM(h.quantity * e.current_price), 0) as total_value
            FROM holdings h
            JOIN etfs e ON h.etf_id = e.id
            WHERE h.portfolio_id = 1
        """)
        total_value = cursor.fetchone()['total_value']
        
        print(f"  - 计算总市值: {total_value:.2f}")
        
        # 更新组合市值
        cursor.execute("""
            UPDATE portfolios 
            SET current_total_assets = %s, last_calculated = NOW()
            WHERE id = 1
        """, (float(total_value),))
        conn.commit()
        
        print("✅ 成功更新组合市值")
        
        # 验证更新
        cursor.execute("SELECT current_total_assets, last_calculated FROM portfolios WHERE id = 1")
        result = cursor.fetchone()
        
        print(f"  - 更新后的资产: {result['current_total_assets']:.2f}")
        print(f"  - 最后计算时间: {result['last_calculated']}")
        
        cursor.close()
        conn.close()
        return True
    
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    print("\n" + "=" * 60)
    print("数据库修复测试")
    print("=" * 60)
    
    results = []
    
    results.append(("etfs表价格字段", test_etfs_table()))
    results.append(("strategic_configs访问", test_strategic_configs()))
    results.append(("portfolios/holdings访问", test_portfolios_and_holdings()))
    
    print("\n" + "=" * 60)
    print("测试结果汇总")
    print("=" * 60)
    
    passed = sum(1 for _, res in results if res)
    total = len(results)
    
    for name, res in results:
        status = "✅ 通过" if res else "❌ 失败"
        print(f"  {status}: {name}")
    
    print(f"\n总体: {passed}/{total} 测试通过")
    
    if passed == total:
        print("\n🎉 所有测试通过！修复成功！")
        return 0
    else:
        print("\n❌ 部分测试失败")
        return 1

if __name__ == "__main__":
    sys.exit(main())

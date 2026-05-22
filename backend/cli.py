#!/usr/bin/env python3
"""
MAQuant 命令行测试工具

用于测试各个业务功能模块
"""

import os
import sys
import traceback

# 添加项目路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def print_menu():
    """打印主菜单"""
    print("=" * 60)
    print("          MAQuant 命令行测试工具")
    print("=" * 60)
    print("  1. 战略资产配置测试")
    print("  2. 再平衡引擎测试")
    print("  3. 风险管理测试")
    print("  4. 信号引擎测试")
    print("  5. 网格策略测试")
    print("  6. 日终监控测试")
    print("  7. 微信推送测试")
    print("  8. 价格获取测试")
    print("  9. 运行全部测试")
    print("  0. 退出")
    print("=" * 60)

def test_strategic_config():
    """测试战略资产配置"""
    print("\n" + "=" * 50)
    print("        测试：战略资产配置")
    print("=" * 50)
    
    try:
        from decimal import Decimal
        from app.core.strategic_config import StrategicConfig, StrategicAsset, ETFCategory
        
        # 测试获取配置
        config = StrategicConfig()
        assets = config.get_strategic_assets()
        
        # 计算动态容忍区间
        tolerance_dict = config.calculate_dynamic_tolerance()
        
        print(f"已加载 {len(assets)} 只战略ETF:")
        print("-" * 50)
        print(f"{'ETF代码':<15} {'名称':<15} {'目标权重':<10} {'容忍区间'}")
        print("-" * 50)
        
        for asset in assets:
            tolerance = tolerance_dict.get(asset.etf_code, {})
            deviation = tolerance.get('deviation', asset.target_weight * Decimal('0.1'))
            print(f"{asset.etf_code:<15} {asset.etf_name:<15} {asset.target_weight:<10.1%} ±{deviation:.1%}")
        
        # 测试K因子获取
        k_factor = config.K_FACTOR
        print("\n当前K因子值:", k_factor)
        
        # 测试权益类ETF判断
        equity_etfs = [a for a in assets if a.asset_category != ETFCategory.BOND_CASH]
        print(f"权益类ETF数量: {len(equity_etfs)}")
        
        print("\n✅ 战略资产配置测试通过")
        
    except Exception as e:
        print(f"\n❌ 测试失败: {e}")
        traceback.print_exc()

def test_rebalancing_engine():
    """测试再平衡引擎"""
    print("\n" + "=" * 50)
    print("        测试：再平衡引擎")
    print("=" * 50)
    
    try:
        from app.rebalancing.calculator import RebalancingCalculator
        from decimal import Decimal
        
        # 测试阈值再平衡
        print("1. 测试阈值再平衡...")
        holdings = [
            {'etf_code': '510330.XSHG', 'quantity': 1000, 'price': Decimal('4.20'), 'current_value': Decimal('4200')},
            {'etf_code': '159915.XSHE', 'quantity': 500, 'price': Decimal('1.50'), 'current_value': Decimal('750')},
            {'etf_code': '513100.XSHG', 'quantity': 300, 'price': Decimal('2.80'), 'current_value': Decimal('840')},
        ]
        cash_balance = Decimal('5000')
        
        orders = RebalancingCalculator.calculate_rebalancing_orders(
            current_holdings=holdings,
            cash_balance=cash_balance,
            rebalance_type='THRESHOLD'
        )
        print(f"   生成调仓订单数: {len(orders)}")
        for order in orders:
            action = "买入" if order['action'] == 'BUY' else "卖出"
            print(f"   - {action} {order['etf_code']}: ¥{order['amount']:,.2f}")
        
        # 测试年度再平衡
        print("\n2. 测试年度再平衡...")
        orders = RebalancingCalculator.calculate_rebalancing_orders(
            current_holdings=holdings,
            cash_balance=cash_balance,
            new_investment=Decimal('10000'),
            rebalance_type='ANNUAL'
        )
        print(f"   年度再平衡订单数: {len(orders)}")
        
        print("\n✅ 再平衡引擎测试通过")
        
    except Exception as e:
        print(f"\n❌ 测试失败: {e}")
        traceback.print_exc()

def test_risk_management():
    """测试风险管理"""
    print("\n" + "=" * 50)
    print("        测试：风险管理")
    print("=" * 50)
    
    try:
        from app.risk.safety_valves import DrawdownCalculator
        from decimal import Decimal
        
        # 测试回撤计算
        print("1. 测试回撤计算...")
        holdings = [
            {'etf_code': '510330.XSHG', 'quantity': 1000, 'price': Decimal('4.20'), 'current_value': Decimal('4200')},
            {'etf_code': '159915.XSHE', 'quantity': 500, 'price': Decimal('1.50'), 'current_value': Decimal('750')},
        ]
        result = DrawdownCalculator.calculate_equity_drawdown(
            holdings=holdings,
            historical_high=Decimal('6000')
        )
        print(f"   权益价值: ¥{result['total_equity_value']:,.2f}")
        print(f"   历史高点: ¥{result['historical_high']:,.2f}")
        print(f"   当前回撤: {result['drawdown_percent']:.1%}")
        print(f"   预警等级: {result['alert_level'] or '无'}")
        
        # 测试回撤预警检查
        print("\n2. 测试回撤预警检查...")
        alert = DrawdownCalculator.check_drawdown_warning(
            holdings=holdings,
            historical_high=Decimal('8000')
        )
        print(f"   预警对象: {'有' if alert else '无'}")
        if alert:
            print(f"   预警级别: {alert.alert_level.name}")
            print(f"   建议动作: {alert.suggested_action[:50]}...")
        
        print("\n✅ 风险管理测试通过")
        
    except Exception as e:
        print(f"\n❌ 测试失败: {e}")
        traceback.print_exc()

def test_signal_engine():
    """测试信号引擎"""
    print("\n" + "=" * 50)
    print("        测试：信号引擎")
    print("=" * 50)
    
    try:
        from app.signal_engine.core import SignalDecisionEngine, SignalLevel, TriggerSource
        from decimal import Decimal
        
        print("1. 测试信号创建...")
        engine = SignalDecisionEngine()
        
        signal = engine._create_signal(
            level=SignalLevel.L3,
            source=TriggerSource.REBALANCE_THRESHOLD,
            alert="测试信号"
        )
        print(f"   信号等级: {signal['level']}")
        print(f"   信号源: {signal['source']}")
        print(f"   创建时间: {signal['timestamp']}")
        
        # 测试日终评估
        print("\n2. 测试日终评估...")
        holdings = [
            {'etf_code': '510330.XSHG', 'quantity': 1000, 'price': Decimal('4.20')},
        ]
        result = engine.daily_evaluation(
            portfolio_id=1,
            holdings=holdings,
            cash_balance=Decimal('5000'),
            historical_high=Decimal('10000')
        )
        print(f"   评估完成，信号数: {len(result.get('signals', []))}")
        
        print("\n✅ 信号引擎测试通过")
        
    except Exception as e:
        print(f"\n❌ 测试失败: {e}")
        traceback.print_exc()

def test_grid_strategy():
    """测试网格策略"""
    print("\n" + "=" * 50)
    print("        测试：网格策略")
    print("=" * 50)
    
    try:
        from app.investment.grid_strategy import GridStrategyEngine, GridConfig, GridState, GridStatus
        from decimal import Decimal
        
        # 测试网格配置创建
        print("1. 测试网格配置创建...")
        grid_config = GridConfig.create_default(
            etf_code='510330.XSHG',
            baseline_price=Decimal('4.00')
        )
        print(f"   ETF代码: {grid_config.etf_code}")
        print(f"   基准价: ¥{grid_config.baseline_price}")
        print(f"   上边界: ¥{grid_config.upper_price}")
        print(f"   下边界: ¥{grid_config.lower_price}")
        print(f"   网格数: {grid_config.grid_count}")
        print(f"   每格金额: ¥{grid_config.amount_per_grid}")
        
        # 测试网格标的选择
        print("\n2. 测试网格标的选择...")
        holdings = [
            {'etf_code': '510330.XSHG', 'quantity': 500, 'price': Decimal('4.00'), 'current_value': Decimal('2000')},
            {'etf_code': '159915.XSHE', 'quantity': 1000, 'price': Decimal('1.50'), 'current_value': Decimal('1500')},
        ]
        selected = GridStrategyEngine.select_grid_target(
            holdings=holdings,
            total_portfolio_value=Decimal('5000')
        )
        if selected:
            print(f"   选中标的: {selected['etf_code']} ({selected['etf_name']})")
            print(f"   当前权重: {selected['current_weight']:.1%}, 目标权重: {selected['target_weight']:.1%}")
            print(f"   负偏离: {selected['deviation']:.1%}")
        else:
            print(f"   选中标的: 无合适标的")
        
        # 测试网格状态创建
        print("\n3. 测试网格状态...")
        from datetime import datetime
        grid_state = GridState(
            config=grid_config,
            status=GridStatus.ACTIVE,
            current_price=Decimal('4.00'),
            filled_orders=[],
            current_positions={},
            created_at=datetime.now(),
            updated_at=datetime.now()
        )
        print(f"   网格状态: {grid_state.status.name}")
        print(f"   当前价格: ¥{grid_state.current_price}")
        
        print("\n✅ 网格策略测试通过")
        
    except Exception as e:
        print(f"\n❌ 测试失败: {e}")
        traceback.print_exc()

def test_portfolio_monitor():
    """测试日终监控"""
    print("\n" + "=" * 50)
    print("        测试：日终监控")
    print("=" * 50)
    
    try:
        from app.portfolio.monitor import PortfolioMonitor
        
        print("1. 测试监控器初始化...")
        monitor = PortfolioMonitor()
        print(f"   监控状态: {'运行中' if monitor.is_monitoring else '已停止'}")
        
        # 测试定时检查
        print("\n2. 测试定时再平衡检查...")
        from datetime import date
        today = date.today()
        rebalance_type = monitor._check_scheduled_rebalancing(today)
        print(f"   今日日期: {today}")
        print(f"   是否触发定时再平衡: {rebalance_type or '否'}")
        
        # 测试日检查时间判断
        from datetime import datetime
        test_time = datetime(2024, 1, 15, 15, 30)
        is_check_time = monitor._is_daily_check_time(test_time)
        print(f"\n3. 测试日终检查时间判断...")
        print(f"   测试时间: 15:30")
        print(f"   是否为检查时间: {'是' if is_check_time else '否'}")
        
        print("\n✅ 日终监控测试通过")
        
    except Exception as e:
        print(f"\n❌ 测试失败: {e}")
        traceback.print_exc()

def test_wechat_pusher():
    """测试微信推送"""
    print("\n" + "=" * 50)
    print("        测试：微信推送")
    print("=" * 50)
    
    try:
        from app.messaging.wechat_pusher import WeChatPusher, MessageType
        
        print("1. 测试推送器初始化...")
        pusher = WeChatPusher()
        print(f"   推送器状态: 已初始化")
        print(f"   推送启用状态: {'已启用' if pusher.enabled else '未启用'}")
        
        # 测试观察信号推送（不实际发送）
        print("\n2. 测试观察信号推送...")
        result = pusher.push_observation_signal("测试观察信号")
        print(f"   推送结果: {'成功(模拟)' if result else '跳过(未启用)'}")
        
        # 测试风险预警推送（不实际发送）
        print("\n3. 测试风险预警推送...")
        result = pusher.push_risk_alert(
            alert_level="YELLOW",
            alert_reason="测试风险预警消息",
            suggested_action="检查持仓，准备备用现金流",
            affected_etfs=["510330.XSHG", "159915.XSHE"]
        )
        print(f"   推送结果: {'成功(模拟)' if result else '跳过(未启用)'}")
        
        # 测试消息推送（不实际发送）
        print("\n4. 测试消息推送...")
        result = pusher.push_message("测试消息内容", MessageType.DAILY_REPORT)
        print(f"   推送结果: {'成功(模拟)' if result else '跳过(未启用)'}")
        print("-" * 40)
        
        print("\n✅ 微信推送测试通过")
        
    except Exception as e:
        print(f"\n❌ 测试失败: {e}")
        traceback.print_exc()

def test_price_service():
    """测试价格获取功能"""
    print("\n" + "=" * 50)
    print("        测试：价格获取")
    print("=" * 50)
    
    try:
        from app.portfolio.price_service import (
            fetch_realtime_price_akshare, 
            fetch_realtime_price_simulation,
            update_realtime_prices,
            price_service
        )
        from app.core.strategic_config import StrategicConfig
        
        # 获取战略ETF列表
        config = StrategicConfig()
        etf_codes = [asset.etf_code for asset in config.get_strategic_assets()]
        
        print("1. 测试单只ETF价格获取...")
        print("-" * 40)
        print(f"{'ETF代码':<15} {'当前价格':<10} {'涨跌额':<10} {'涨跌幅':<10}")
        print("-" * 40)
        
        for etf_code in etf_codes:
            price, change, percent = fetch_realtime_price_akshare(etf_code)
            if price:
                change_sign = "+" if change > 0 else ""
                percent_sign = "+" if percent > 0 else ""
                print(f"{etf_code:<15} {price:<10.3f} {change_sign}{change:<9.3f} {percent_sign}{percent:<9.2f}%")
            else:
                print(f"{etf_code:<15} 获取失败")
        
        # 测试模拟价格
        print("\n2. 测试模拟价格获取...")
        etf_code = '510330.XSHG'
        price, change, percent = fetch_realtime_price_simulation(etf_code)
        print(f"   {etf_code}: ¥{price:.3f}, 涨跌: {change:.3f}, 幅度: {percent:.2f}%")
        
        # 测试价格服务映射
        print("\n3. 测试价格服务实例...")
        print(f"   ETF映射数量: {len(price_service.etf_mapping)}")
        
        print("\n✅ 价格获取测试通过")
        
    except Exception as e:
        print(f"\n❌ 测试失败: {e}")
        traceback.print_exc()

def run_all_tests():
    """运行全部测试"""
    print("\n" + "=" * 60)
    print("          运行全部功能测试")
    print("=" * 60)
    
    test_strategic_config()
    test_rebalancing_engine()
    test_risk_management()
    test_signal_engine()
    test_grid_strategy()
    test_portfolio_monitor()
    test_wechat_pusher()
    test_price_service()
    
    print("\n" + "=" * 60)
    print("          全部测试完成")
    print("=" * 60)

def run_test_by_option(option):
    """根据选项运行测试"""
    if option == '1':
        test_strategic_config()
    elif option == '2':
        test_rebalancing_engine()
    elif option == '3':
        test_risk_management()
    elif option == '4':
        test_signal_engine()
    elif option == '5':
        test_grid_strategy()
    elif option == '6':
        test_portfolio_monitor()
    elif option == '7':
        test_wechat_pusher()
    elif option == '8':
        test_price_service()
    elif option == '9':
        run_all_tests()
    else:
        print(f"❌ 无效选项: {option}")

def main():
    """主入口"""
    import sys
    
    # 支持命令行参数模式
    if len(sys.argv) > 1:
        option = sys.argv[1]
        run_test_by_option(option)
        return
    
    # 交互式模式
    while True:
        print_menu()
        
        try:
            choice = input("请输入测试选项 [0-9]: ").strip()
            
            if choice == '0':
                print("\n👋 退出测试工具")
                break
            else:
                run_test_by_option(choice)
                
        except KeyboardInterrupt:
            print("\n\n👋 用户中断，退出测试工具")
            break
        except Exception as e:
            print(f"\n❌ 菜单执行错误: {e}")
            
        try:
            input("\n按回车键继续...")
            os.system('clear' if os.name == 'posix' else 'cls')
        except EOFError:
            break

if __name__ == '__main__':
    main()
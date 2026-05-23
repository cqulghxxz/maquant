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

# 颜色定义
class Colors:
    RESET = "\033[0m"
    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BLUE = "\033[34m"
    MAGENTA = "\033[35m"
    CYAN = "\033[36m"
    WHITE = "\033[37m"
    BOLD = "\033[1m"
    UNDERLINE = "\033[4m"

def print_menu():
    """打印主菜单"""
    print(f"\n{Colors.BOLD}{Colors.CYAN}{'=' * 68}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.CYAN}  🚀 {'MAQuant 命令行测试工具':^56} 🚀{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.CYAN}{'=' * 68}{Colors.RESET}")
    print(f"  {Colors.YELLOW}1.{Colors.RESET} 📊 战略资产配置测试")
    print(f"  {Colors.YELLOW}2.{Colors.RESET} 🔄 再平衡引擎测试")
    print(f"  {Colors.YELLOW}3.{Colors.RESET} 🛡️  风险管理测试")
    print(f"  {Colors.YELLOW}4.{Colors.RESET} 📡 信号引擎测试")
    print(f"  {Colors.YELLOW}5.{Colors.RESET} 🎯 网格策略测试")
    print(f"  {Colors.YELLOW}6.{Colors.RESET} ⏰ 日终监控测试")
    print(f"  {Colors.YELLOW}7.{Colors.RESET} 💬 微信推送测试")
    print(f"  {Colors.YELLOW}8.{Colors.RESET} 💹 价格获取测试")
    print(f"  {Colors.YELLOW}P.{Colors.RESET} ⚡ 性能基准测试")
    print(f"  {Colors.YELLOW}9.{Colors.RESET} 🏆 运行全部测试")
    print(f"  {Colors.RED}0.{Colors.RESET} 👋 退出")
    print(f"{Colors.BOLD}{Colors.CYAN}{'=' * 68}{Colors.RESET}\n")

def print_test_header(title, icon):
    """打印测试标题"""
    print(f"\n{Colors.BOLD}{Colors.BLUE}{'━' * 60}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.BLUE}  {icon}  {title:^48}  {icon}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.BLUE}{'━' * 60}{Colors.RESET}\n")

def print_success():
    """打印成功信息"""
    print(f"\n{Colors.BOLD}{Colors.GREEN}✅ 测试通过{Colors.RESET}\n")

def print_error():
    """打印失败信息"""
    print(f"\n{Colors.BOLD}{Colors.RED}❌ 测试失败{Colors.RESET}\n")

def print_separator():
    """打印分隔线"""
    print(f"{Colors.CYAN}{'-' * 60}{Colors.RESET}")

def test_strategic_config():
    """测试战略资产配置"""
    print_test_header("战略资产配置", "📊")
    
    try:
        from decimal import Decimal
        from app.core.strategic_config import StrategicConfig, StrategicAsset, ETFCategory
        
        # 测试获取配置
        config = StrategicConfig()
        assets = config.get_strategic_assets()
        
        # 计算动态容忍区间
        tolerance_dict = config.calculate_dynamic_tolerance()
        
        print(f"{Colors.MAGENTA}📈 已加载 {len(assets)} 只战略ETF:{Colors.RESET}")
        print_separator()
        print(f"{Colors.BOLD}{'ETF代码':<15} {'名称':<15} {'目标权重':<10} {'容忍区间'}{Colors.RESET}")
        print_separator()
        
        for asset in assets:
            tolerance = tolerance_dict.get(asset.etf_code, {})
            deviation = tolerance.get('deviation', asset.target_weight * Decimal('0.1'))
            print(f"{Colors.WHITE}{asset.etf_code:<15} {asset.etf_name:<15} {asset.target_weight:<10.1%} ±{deviation:.1%}{Colors.RESET}")
        
        # 测试K因子获取
        k_factor = config.K_FACTOR
        print(f"\n{Colors.CYAN}🔢 当前K因子值: {Colors.BOLD}{k_factor}{Colors.RESET}")
        
        # 测试权益类ETF判断
        equity_etfs = [a for a in assets if a.asset_category != ETFCategory.BOND_CASH]
        print(f"{Colors.CYAN}💼 权益类ETF数量: {Colors.BOLD}{len(equity_etfs)}{Colors.RESET}")
        
        print_success()
        
    except Exception as e:
        print_error()
        print(f"{Colors.RED}错误信息: {e}{Colors.RESET}")
        traceback.print_exc()

def test_rebalancing_engine():
    """测试再平衡引擎"""
    print_test_header("再平衡引擎", "🔄")
    
    try:
        from app.rebalancing.calculator import RebalancingCalculator
        from decimal import Decimal
        
        # 测试阈值再平衡
        print(f"{Colors.MAGENTA}1️⃣ 测试阈值再平衡...{Colors.RESET}")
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
        print(f"   {Colors.CYAN}📋 生成调仓订单数: {Colors.BOLD}{len(orders)}{Colors.RESET}")
        for order in orders:
            action = "📥 买入" if order['action'] == 'BUY' else "📤 卖出"
            print(f"   {action} {order['etf_code']}: {Colors.GREEN}¥{order['amount']:,.2f}{Colors.RESET}")
        
        # 测试年度再平衡
        print(f"\n{Colors.MAGENTA}2️⃣ 测试年度再平衡...{Colors.RESET}")
        orders = RebalancingCalculator.calculate_rebalancing_orders(
            current_holdings=holdings,
            cash_balance=cash_balance,
            new_investment=Decimal('10000'),
            rebalance_type='ANNUAL'
        )
        print(f"   {Colors.CYAN}📅 年度再平衡订单数: {Colors.BOLD}{len(orders)}{Colors.RESET}")
        
        print_success()
        
    except Exception as e:
        print_error()
        print(f"{Colors.RED}错误信息: {e}{Colors.RESET}")
        traceback.print_exc()

def test_risk_management():
    """测试风险管理"""
    print_test_header("风险管理", "🛡️")
    
    try:
        from app.risk.safety_valves import DrawdownCalculator
        from decimal import Decimal
        
        # 测试回撤计算
        print(f"{Colors.MAGENTA}1️⃣ 测试回撤计算...{Colors.RESET}")
        holdings = [
            {'etf_code': '510330.XSHG', 'quantity': 1000, 'price': Decimal('4.20'), 'current_value': Decimal('4200')},
            {'etf_code': '159915.XSHE', 'quantity': 500, 'price': Decimal('1.50'), 'current_value': Decimal('750')},
        ]
        result = DrawdownCalculator.calculate_equity_drawdown(
            holdings=holdings,
            historical_high=Decimal('6000')
        )
        print(f"   {Colors.CYAN}💰 权益价值: {Colors.GREEN}¥{result['total_equity_value']:,.2f}{Colors.RESET}")
        print(f"   {Colors.CYAN}📈 历史高点: {Colors.GREEN}¥{result['historical_high']:,.2f}{Colors.RESET}")
        print(f"   {Colors.CYAN}📉 当前回撤: {Colors.RED}{result['drawdown_percent']:.1%}{Colors.RESET}")
        alert_color = Colors.YELLOW if result['alert_level'] else Colors.GREEN
        print(f"   {Colors.CYAN}⚠️  预警等级: {alert_color}{result['alert_level'] or '无'}{Colors.RESET}")
        
        # 测试回撤预警检查
        print(f"\n{Colors.MAGENTA}2️⃣ 测试回撤预警检查...{Colors.RESET}")
        alert = DrawdownCalculator.check_drawdown_warning(
            holdings=holdings,
            historical_high=Decimal('8000')
        )
        print(f"   {Colors.CYAN}🎯 预警对象: {Colors.GREEN}{'有' if alert else '无'}{Colors.RESET}")
        if alert:
            print(f"   {Colors.CYAN}🚨 预警级别: {Colors.RED}{alert.alert_level.name}{Colors.RESET}")
            print(f"   {Colors.CYAN}💡 建议动作: {Colors.YELLOW}{alert.suggested_action[:50]}...{Colors.RESET}")
        
        print_success()
        
    except Exception as e:
        print_error()
        print(f"{Colors.RED}错误信息: {e}{Colors.RESET}")
        traceback.print_exc()

def test_signal_engine():
    """测试信号引擎"""
    print_test_header("信号引擎", "📡")
    
    try:
        from app.signal_engine.core import SignalDecisionEngine, SignalLevel, TriggerSource
        from decimal import Decimal
        
        print(f"{Colors.MAGENTA}1️⃣ 测试信号创建...{Colors.RESET}")
        engine = SignalDecisionEngine()
        
        signal = engine._create_signal(
            level=SignalLevel.L3,
            source=TriggerSource.REBALANCE_THRESHOLD,
            alert="测试信号"
        )
        print(f"   {Colors.CYAN}📊 信号等级: {Colors.BOLD}{signal['level']}{Colors.RESET}")
        print(f"   {Colors.CYAN}📍 信号源: {Colors.BOLD}{signal['source']}{Colors.RESET}")
        print(f"   {Colors.CYAN}⏱️  创建时间: {Colors.BOLD}{signal['timestamp']}{Colors.RESET}")
        
        # 测试日终评估
        print(f"\n{Colors.MAGENTA}2️⃣ 测试日终评估...{Colors.RESET}")
        holdings = [
            {'etf_code': '510330.XSHG', 'quantity': 1000, 'price': Decimal('4.20')},
        ]
        result = engine.daily_evaluation(
            portfolio_id=1,
            holdings=holdings,
            cash_balance=Decimal('5000'),
            historical_high=Decimal('10000')
        )
        print(f"   {Colors.CYAN}✅ 评估完成，信号数: {Colors.BOLD}{len(result.get('signals', []))}{Colors.RESET}")
        
        print_success()
        
    except Exception as e:
        print_error()
        print(f"{Colors.RED}错误信息: {e}{Colors.RESET}")
        traceback.print_exc()

def test_grid_strategy():
    """测试网格策略"""
    print_test_header("网格策略", "🎯")
    
    try:
        from app.investment.grid_strategy import GridStrategyEngine, GridConfig, GridState, GridStatus
        from decimal import Decimal
        
        # 测试网格配置创建
        print(f"{Colors.MAGENTA}1️⃣ 测试网格配置创建...{Colors.RESET}")
        grid_config = GridConfig.create_default(
            etf_code='510330.XSHG',
            baseline_price=Decimal('4.00')
        )
        print(f"   {Colors.CYAN}📌 ETF代码: {Colors.BOLD}{grid_config.etf_code}{Colors.RESET}")
        print(f"   {Colors.CYAN}💵 基准价: {Colors.GREEN}¥{grid_config.baseline_price}{Colors.RESET}")
        print(f"   {Colors.CYAN}📈 上边界: {Colors.GREEN}¥{grid_config.upper_price}{Colors.RESET}")
        print(f"   {Colors.CYAN}📉 下边界: {Colors.GREEN}¥{grid_config.lower_price}{Colors.RESET}")
        print(f"   {Colors.CYAN}🔢 网格数: {Colors.BOLD}{grid_config.grid_count}{Colors.RESET}")
        print(f"   {Colors.CYAN}💰 每格金额: {Colors.GREEN}¥{grid_config.amount_per_grid}{Colors.RESET}")
        
        # 测试网格标的选择
        print(f"\n{Colors.MAGENTA}2️⃣ 测试网格标的选择...{Colors.RESET}")
        holdings = [
            {'etf_code': '510330.XSHG', 'quantity': 500, 'price': Decimal('4.00'), 'current_value': Decimal('2000')},
            {'etf_code': '159915.XSHE', 'quantity': 1000, 'price': Decimal('1.50'), 'current_value': Decimal('1500')},
        ]
        selected = GridStrategyEngine.select_grid_target(
            holdings=holdings,
            total_portfolio_value=Decimal('5000')
        )
        if selected:
            print(f"   {Colors.CYAN}🎯 选中标的: {Colors.BOLD}{selected['etf_code']} ({selected['etf_name']}){Colors.RESET}")
            print(f"   {Colors.CYAN}📊 当前权重: {Colors.YELLOW}{selected['current_weight']:.1%}{Colors.RESET}, {Colors.CYAN}目标权重: {Colors.GREEN}{selected['target_weight']:.1%}{Colors.RESET}")
            print(f"   {Colors.CYAN}📉 负偏离: {Colors.RED}{selected['deviation']:.1%}{Colors.RESET}")
        else:
            print(f"   {Colors.CYAN}🎯 选中标的: {Colors.YELLOW}无合适标的{Colors.RESET}")
        
        # 测试网格状态创建
        print(f"\n{Colors.MAGENTA}3️⃣ 测试网格状态...{Colors.RESET}")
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
        print(f"   {Colors.CYAN}🔄 网格状态: {Colors.GREEN}{grid_state.status.name}{Colors.RESET}")
        print(f"   {Colors.CYAN}💵 当前价格: {Colors.GREEN}¥{grid_state.current_price}{Colors.RESET}")
        
        print_success()
        
    except Exception as e:
        print_error()
        print(f"{Colors.RED}错误信息: {e}{Colors.RESET}")
        traceback.print_exc()

def test_portfolio_monitor():
    """测试日终监控"""
    print_test_header("日终监控", "⏰")
    
    try:
        from app.portfolio.monitor import PortfolioMonitor
        
        print(f"{Colors.MAGENTA}1️⃣ 测试监控器初始化...{Colors.RESET}")
        monitor = PortfolioMonitor()
        status_color = Colors.GREEN if monitor.is_monitoring else Colors.YELLOW
        print(f"   {Colors.CYAN}📊 监控状态: {status_color}{'运行中' if monitor.is_monitoring else '已停止'}{Colors.RESET}")
        
        # 测试定时检查
        print(f"\n{Colors.MAGENTA}2️⃣ 测试定时再平衡检查...{Colors.RESET}")
        from datetime import date
        today = date.today()
        rebalance_type = monitor._check_scheduled_rebalancing(today)
        print(f"   {Colors.CYAN}📅 今日日期: {Colors.BOLD}{today}{Colors.RESET}")
        trigger_color = Colors.GREEN if rebalance_type else Colors.YELLOW
        print(f"   {Colors.CYAN}🔔 是否触发定时再平衡: {trigger_color}{rebalance_type or '否'}{Colors.RESET}")
        
        # 测试日检查时间判断
        from datetime import datetime
        test_time = datetime(2024, 1, 15, 15, 30)
        is_check_time = monitor._is_daily_check_time(test_time)
        print(f"\n{Colors.MAGENTA}3️⃣ 测试日终检查时间判断...{Colors.RESET}")
        print(f"   {Colors.CYAN}🕐 测试时间: {Colors.BOLD}15:30{Colors.RESET}")
        check_color = Colors.GREEN if is_check_time else Colors.YELLOW
        print(f"   {Colors.CYAN}✅ 是否为检查时间: {check_color}{'是' if is_check_time else '否'}{Colors.RESET}")
        
        print_success()
        
    except Exception as e:
        print_error()
        print(f"{Colors.RED}错误信息: {e}{Colors.RESET}")
        traceback.print_exc()

def test_wechat_pusher():
    """测试微信推送"""
    print_test_header("微信推送", "💬")
    
    try:
        from app.messaging.wechat_pusher import WeChatPusher, MessageType
        
        print(f"{Colors.MAGENTA}1️⃣ 测试推送器初始化...{Colors.RESET}")
        pusher = WeChatPusher()
        print(f"   {Colors.CYAN}✅ 推送器状态: {Colors.GREEN}已初始化{Colors.RESET}")
        enabled_color = Colors.GREEN if pusher.enabled else Colors.YELLOW
        print(f"   {Colors.CYAN}🔔 推送启用状态: {enabled_color}{'已启用' if pusher.enabled else '未启用'}{Colors.RESET}")
        
        # 测试观察信号推送（不实际发送）
        print(f"\n{Colors.MAGENTA}2️⃣ 测试观察信号推送...{Colors.RESET}")
        result = pusher.push_observation_signal("测试观察信号")
        result_color = Colors.GREEN if result else Colors.YELLOW
        print(f"   {Colors.CYAN}📤 推送结果: {result_color}{'成功(模拟)' if result else '跳过(未启用)'}{Colors.RESET}")
        
        # 测试风险预警推送（不实际发送）
        print(f"\n{Colors.MAGENTA}3️⃣ 测试风险预警推送...{Colors.RESET}")
        result = pusher.push_risk_alert(
            alert_level="YELLOW",
            alert_reason="测试风险预警消息",
            suggested_action="检查持仓，准备备用现金流",
            affected_etfs=["510330.XSHG", "159915.XSHE"]
        )
        result_color = Colors.GREEN if result else Colors.YELLOW
        print(f"   {Colors.CYAN}🚨 推送结果: {result_color}{'成功(模拟)' if result else '跳过(未启用)'}{Colors.RESET}")
        
        # 测试消息推送（不实际发送）
        print(f"\n{Colors.MAGENTA}4️⃣ 测试消息推送...{Colors.RESET}")
        result = pusher.push_message("测试消息内容", MessageType.DAILY_REPORT)
        result_color = Colors.GREEN if result else Colors.YELLOW
        print(f"   {Colors.CYAN}💬 推送结果: {result_color}{'成功(模拟)' if result else '跳过(未启用)'}{Colors.RESET}")
        print_separator()
        
        print_success()
        
    except Exception as e:
        print_error()
        print(f"{Colors.RED}错误信息: {e}{Colors.RESET}")
        traceback.print_exc()

def test_price_service():
    """测试价格获取功能"""
    print_test_header("价格获取", "💹")
    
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
        
        print(f"{Colors.MAGENTA}1️⃣ 测试单只ETF价格获取...{Colors.RESET}")
        print_separator()
        print(f"{Colors.BOLD}{'ETF代码':<15} {'当前价格':<10} {'涨跌额':<10} {'涨跌幅':<10}{Colors.RESET}")
        print_separator()
        
        for etf_code in etf_codes:
            price, change, percent = fetch_realtime_price_akshare(etf_code)
            if price:
                change_sign = "+" if change > 0 else ""
                percent_sign = "+" if percent > 0 else ""
                change_color = Colors.GREEN if change >= 0 else Colors.RED
                print(f"{Colors.WHITE}{etf_code:<15} {Colors.GREEN}{price:<10.3f} {change_color}{change_sign}{change:<9.3f} {percent_sign}{percent:<9.2f}%{Colors.RESET}")
            else:
                print(f"{Colors.YELLOW}{etf_code:<15} 获取失败{Colors.RESET}")
        
        # 测试模拟价格
        print(f"\n{Colors.MAGENTA}2️⃣ 测试模拟价格获取...{Colors.RESET}")
        etf_code = '510330.XSHG'
        price, change, percent = fetch_realtime_price_simulation(etf_code)
        change_color = Colors.GREEN if change >= 0 else Colors.RED
        print(f"   {Colors.CYAN}📌 {etf_code}: {Colors.GREEN}¥{price:.3f}{Colors.RESET}, {Colors.CYAN}涨跌: {change_color}{change:.3f}{Colors.RESET}, {Colors.CYAN}幅度: {change_color}{percent:.2f}%{Colors.RESET}")
        
        # 测试价格服务映射
        print(f"\n{Colors.MAGENTA}3️⃣ 测试价格服务实例...{Colors.RESET}")
        print(f"   {Colors.CYAN}📋 ETF映射数量: {Colors.BOLD}{len(price_service.etf_mapping)}{Colors.RESET}")
        
        print_success()
        
    except Exception as e:
        print_error()
        print(f"{Colors.RED}错误信息: {e}{Colors.RESET}")
        traceback.print_exc()

def run_all_tests():
    """运行全部测试"""
    print(f"\n{Colors.BOLD}{Colors.CYAN}{'=' * 68}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.CYAN}  🏆 {'运行全部功能测试':^52}  🏆{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.CYAN}{'=' * 68}{Colors.RESET}\n")
    
    test_strategic_config()
    test_rebalancing_engine()
    test_risk_management()
    test_signal_engine()
    test_grid_strategy()
    test_portfolio_monitor()
    test_wechat_pusher()
    test_price_service()
    
    print(f"\n{Colors.BOLD}{Colors.CYAN}{'=' * 68}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.CYAN}  ✅ {'全部测试完成':^54}  ✅{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.CYAN}{'=' * 68}{Colors.RESET}\n")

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
    elif option in ['p', 'P']:
        test_performance()
    elif option == '9':
        run_all_tests()
    else:
        print(f"\n{Colors.BOLD}{Colors.RED}❌ 无效选项: {option}{Colors.RESET}\n")

def test_performance():
    """性能基准测试"""
    print_test_header("性能基准测试", "⚡")
    
    try:
        from app.portfolio.price_service import benchmark_price_fetch
        from app.core.strategic_config import StrategicConfig
        
        # 获取测试ETF列表
        config = StrategicConfig()
        etf_codes = [asset.etf_code for asset in config.get_strategic_assets()]
        
        print(f"{Colors.MAGENTA}📊 测试目标: {Colors.BOLD}{len(etf_codes)} 个ETF{Colors.RESET}")
        print(f"{Colors.CYAN}ETF列表: {', '.join(etf_codes)}{Colors.RESET}\n")
        
        # 运行性能测试
        benchmark_price_fetch(etf_codes, iterations=3)
        
        print_success()
        
    except Exception as e:
        print_error()
        print(f"{Colors.RED}错误信息: {e}{Colors.RESET}")
        traceback.print_exc()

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
            choice = input(f"{Colors.BOLD}{Colors.CYAN}请输入测试选项 [0-9] 或 P: {Colors.RESET}").strip()
            
            if choice == '0':
                print(f"\n{Colors.BOLD}{Colors.YELLOW}👋 退出测试工具{Colors.RESET}\n")
                break
            else:
                run_test_by_option(choice)
                
        except KeyboardInterrupt:
            print(f"\n\n{Colors.BOLD}{Colors.YELLOW}👋 用户中断，退出测试工具{Colors.RESET}\n")
            break
        except Exception as e:
            print(f"\n{Colors.BOLD}{Colors.RED}❌ 菜单执行错误: {e}{Colors.RESET}\n")
            
        try:
            input(f"\n{Colors.BOLD}{Colors.CYAN}按回车键继续...{Colors.RESET}")
            os.system('clear' if os.name == 'posix' else 'cls')
        except EOFError:
            break

if __name__ == '__main__':
    main()
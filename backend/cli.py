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
        from app.services.config import StrategicConfig, StrategicAsset, ETFCategory
        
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
        from app.services.rebalancing import RebalancingCalculator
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
        from app.services.risk import DrawdownCalculator, calculate_portfolio_risk
        from decimal import Decimal
        
        # 测试回撤计算
        print(f"{Colors.MAGENTA}1️⃣ 测试回撤计算...{Colors.RESET}")
        current_value = Decimal('5000')
        peak_value = Decimal('6000')
        
        drawdown = DrawdownCalculator.calculate_equity_drawdown(current_value, peak_value)
        alert_level = DrawdownCalculator.check_drawdown_warning(drawdown)
        actions = DrawdownCalculator.get_risk_actions(alert_level, current_value)
        
        print(f"   {Colors.CYAN}💰 当前价值: {Colors.GREEN}¥{current_value:,.2f}{Colors.RESET}")
        print(f"   {Colors.CYAN}📈 历史高点: {Colors.GREEN}¥{peak_value:,.2f}{Colors.RESET}")
        print(f"   {Colors.CYAN}📉 当前回撤: {Colors.RED}{float(drawdown):.1%}{Colors.RESET}")
        print(f"   {Colors.CYAN}⚠️  预警等级: {Colors.YELLOW}{alert_level.value}{Colors.RESET}")
        print(f"   {Colors.CYAN}💡 建议策略: {Colors.GREEN}{actions['invest_strategy']}{Colors.RESET}")
        
        print_success()
        
    except Exception as e:
        print_error()
        print(f"{Colors.RED}错误信息: {e}{Colors.RESET}")
        traceback.print_exc()

def test_signal_engine():
    """测试信号引擎"""
    print_test_header("信号引擎", "📡")
    
    try:
        from app.services.signal import SignalDecisionEngine, SignalLevel, TriggerSource
        from decimal import Decimal
        
        print(f"{Colors.MAGENTA}1️⃣ 测试信号创建...{Colors.RESET}")
        signal = SignalDecisionEngine.generate_signal(
            TriggerSource.REBALANCE_CHECK,
            {'need_rebalance': True, 'etf_code': '510330.XSHG'}
        )
        print(f"   {Colors.CYAN}📊 信号等级: {Colors.BOLD}{signal['level']}{Colors.RESET}")
        print(f"   {Colors.CYAN}📍 信号源: {Colors.BOLD}{signal['trigger']}{Colors.RESET}")
        print(f"   {Colors.CYAN}💬 信号消息: {Colors.BOLD}{signal['message']}{Colors.RESET}")
        
        # 测试日终评估
        print(f"\n{Colors.MAGENTA}2️⃣ 测试日终评估...{Colors.RESET}")
        daily_signal = SignalDecisionEngine.generate_signal(
            TriggerSource.DAILY_CHECK,
            {'drawdown': 0.10, 'portfolio_value': 5000}
        )
        print(f"   {Colors.CYAN}✅ 日终信号: {Colors.BOLD}{daily_signal['level']}{Colors.RESET}")
        print(f"   {Colors.CYAN}💬 消息: {Colors.BOLD}{daily_signal['message']}{Colors.RESET}")
        
        print_success()
        
    except Exception as e:
        print_error()
        print(f"{Colors.RED}错误信息: {e}{Colors.RESET}")
        traceback.print_exc()

def test_grid_strategy():
    """测试网格策略"""
    print_test_header("网格策略", "🎯")
    
    try:
        from app.services.grid import GridStrategyEngine, GridConfig, GridState, GridStatus
        from decimal import Decimal
        
        # 测试网格配置
        print(f"{Colors.MAGENTA}1️⃣ 测试网格配置...{Colors.RESET}")
        print(f"   {Colors.CYAN}📏 网格数量: {Colors.BOLD}{GridConfig.GRID_COUNT}{Colors.RESET}")
        print(f"   {Colors.CYAN}📐 价格范围: {Colors.BOLD}±{float(GridConfig.PRICE_RANGE)*100:.0f}%{Colors.RESET}")
        print(f"   {Colors.CYAN}💥 破网阈值: {Colors.BOLD}{float(GridConfig.BROKEN_THRESHOLD)*100:.0f}%{Colors.RESET}")
        
        # 测试网格状态
        print(f"\n{Colors.MAGENTA}2️⃣ 测试网格状态...{Colors.RESET}")
        state = GridState('510330.XSHG', 4.0)
        print(f"   {Colors.CYAN}📌 ETF代码: {Colors.BOLD}{state.etf_code}{Colors.RESET}")
        print(f"   {Colors.CYAN}💵 基准价: {Colors.GREEN}¥{state.reference_price}{Colors.RESET}")
        print(f"   {Colors.CYAN}🔄 状态: {Colors.GREEN}{state.status.value}{Colors.RESET}")
        
        # 测试破网检查
        print(f"\n{Colors.MAGENTA}3️⃣ 测试破网检查...{Colors.RESET}")
        test_state = {'etf_code': '510330.XSHG', 'current_price': 4.8, 'reference_price': 4.0}
        is_broken = GridStrategyEngine.check_breakage(test_state)
        print(f"   {Colors.CYAN}💥 是否破网: {Colors.RED}{'是' if is_broken else '否'}{Colors.RESET}")
        
        print_success()
        
    except Exception as e:
        print_error()
        print(f"{Colors.RED}错误信息: {e}{Colors.RESET}")
        traceback.print_exc()

def test_portfolio_monitor():
    """测试日终监控"""
    print_test_header("日终监控", "⏰")
    
    try:
        from datetime import date, datetime
        
        print(f"{Colors.MAGENTA}1️⃣ 测试监控时间检查...{Colors.RESET}")
        today = date.today()
        current_time = datetime.now()
        
        # 检查是否是日终时间（15:30后）
        is_check_time = current_time.hour >= 15 and current_time.minute >= 30
        print(f"   {Colors.CYAN}📅 今日日期: {Colors.BOLD}{today}{Colors.RESET}")
        print(f"   {Colors.CYAN}🕐 当前时间: {Colors.BOLD}{current_time.strftime('%H:%M')}{Colors.RESET}")
        print(f"   {Colors.CYAN}🔔 日终检查时间: {Colors.GREEN}{'是' if is_check_time else '否'}{Colors.RESET}")
        
        # 检查是否需要季度再平衡
        quarter = (today.month - 1) // 3 + 1
        print(f"\n{Colors.MAGENTA}2️⃣ 测试定时再平衡检查...{Colors.RESET}")
        print(f"   {Colors.CYAN}📅 当前季度: {Colors.BOLD}Q{quarter}{Colors.RESET}")
        print(f"   {Colors.CYAN}🔔 定时再平衡: {Colors.GREEN}季度/年度{Colors.RESET}")
        
        print_success()
        
    except Exception as e:
        print_error()
        print(f"{Colors.RED}错误信息: {e}{Colors.RESET}")
        traceback.print_exc()

def test_wechat_pusher():
    """测试微信推送"""
    print_test_header("微信推送", "💬")
    
    try:
        from app.services.grid import WeChatPusher, MessageType
        
        print(f"{Colors.MAGENTA}1️⃣ 测试推送器初始化...{Colors.RESET}")
        pusher = WeChatPusher()
        print(f"   {Colors.CYAN}✅ 推送器状态: {Colors.GREEN}已初始化{Colors.RESET}")
        enabled_color = Colors.GREEN if pusher.enabled else Colors.YELLOW
        print(f"   {Colors.CYAN}🔔 推送启用状态: {enabled_color}{'已启用' if pusher.enabled else '未启用'}{Colors.RESET}")
        
        # 测试消息推送
        print(f"\n{Colors.MAGENTA}2️⃣ 测试消息推送...{Colors.RESET}")
        result = pusher.push_message(MessageType.OBSERVE, {'message': '测试消息'})
        result_color = Colors.GREEN if result else Colors.YELLOW
        print(f"   {Colors.CYAN}📤 推送结果: {result_color}{'成功' if result else '跳过(未启用)'}{Colors.RESET}")
        
        # 测试风险预警推送
        print(f"\n{Colors.MAGENTA}3️⃣ 测试风险预警推送...{Colors.RESET}")
        result = pusher.push_risk_warning('YELLOW', 0.15)
        result_color = Colors.GREEN if result else Colors.YELLOW
        print(f"   {Colors.CYAN}🚨 推送结果: {result_color}{'成功' if result else '跳过(未启用)'}{Colors.RESET}")
        
        # 测试再平衡信号推送
        print(f"\n{Colors.MAGENTA}4️⃣ 测试再平衡信号推送...{Colors.RESET}")
        result = pusher.push_rebalance_signal({'level': 'L2', 'message': '需要再平衡'})
        result_color = Colors.GREEN if result else Colors.YELLOW
        print(f"   {Colors.CYAN}🔄 推送结果: {result_color}{'成功' if result else '跳过(未启用)'}{Colors.RESET}")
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
        from app.services.portfolio import (
            fetch_realtime_price_akshare, 
            update_realtime_prices,
            price_service
        )
        from app.services.config import StrategicConfig
        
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
        print(f"\n{Colors.MAGENTA}2️⃣ 测试缓存机制...{Colors.RESET}")
        etf_code = '510330.XSHG'
        # 第二次获取应该命中缓存
        price, change, percent = price_service.get_etf_price(etf_code)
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
        from app.services.portfolio import benchmark_price_fetch
        from app.services.config import StrategicConfig
        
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
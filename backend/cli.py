#!/usr/bin/env python3
"""
MAQuant 命令行测试工具

用于测试各个业务功能模块
"""

import os
import sys
import traceback

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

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

def print_header():
    """打印主菜单"""
    print(f"\n{Colors.BOLD}{Colors.CYAN}{'=' * 68}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.CYAN}  🚀 {'MAQuant 命令行测试工具':^56} 🚀{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.CYAN}{'=' * 68}{Colors.RESET}")
    print(f"  {Colors.YELLOW}1.{Colors.RESET} 💹 价格获取测试")
    print(f"  {Colors.YELLOW}2.{Colors.RESET} 📊 战略资产配置测试")
    print(f"  {Colors.YELLOW}3.{Colors.RESET} 🛡️  风险管理测试")
    print(f"  {Colors.YELLOW}4.{Colors.RESET} 🔄 再平衡引擎测试")
    print(f"  {Colors.YELLOW}5.{Colors.RESET} 📡 信号引擎测试")
    print(f"  {Colors.YELLOW}6.{Colors.RESET} 🎯 网格策略测试")
    print(f"  {Colors.YELLOW}7.{Colors.RESET} 💬 微信推送测试")
    print(f"  {Colors.YELLOW}8.{Colors.RESET} ⏰ 日终监控测试")
    print(f"  {Colors.YELLOW}9.{Colors.RESET} 🌐 前端页面验证")
    print(f"  {Colors.YELLOW}P.{Colors.RESET} ⚡ 性能基准测试")
    print(f"  {Colors.YELLOW}A.{Colors.RESET} 🏆 运行全部测试")
    print(f"  {Colors.RED}0.{Colors.RESET} 👋 退出")
    print(f"{Colors.BOLD}{Colors.CYAN}{'=' * 68}{Colors.RESET}\n")

def print_title(title, icon):
    print(f"\n{Colors.BOLD}{Colors.BLUE}{'─' * 50}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.BLUE}  {icon}  {title}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.BLUE}{'─' * 50}{Colors.RESET}\n")

def print_ok():
    print(f"\n{Colors.BOLD}{Colors.GREEN}✅ 通过{Colors.RESET}\n")

def print_fail():
    print(f"\n{Colors.BOLD}{Colors.RED}❌ 失败{Colors.RESET}\n")

def print_line():
    print(f"{Colors.CYAN}{'─' * 50}{Colors.RESET}")

# ==================== 1. 价格服务 ====================
def test_1_price_service():
    """1. 价格服务 - 基础数据源"""
    print_title("1. 价格服务", "💹")
    
    try:
        from app.services.portfolio import fetch_realtime_price_akshare, price_service
        from app.services.config import StrategicConfig
        
        config = StrategicConfig()
        etf_codes = [a.etf_code for a in config.get_strategic_assets()]
        
        print(f"{Colors.MAGENTA}📌 测试ETF价格获取:{Colors.RESET}")
        print_line()
        print(f"{Colors.BOLD}{'ETF':<15} {'价格':<10} {'涨跌':<10} {'幅度'}{Colors.RESET}")
        print_line()
        
        for code in etf_codes:
            price, change, percent = fetch_realtime_price_akshare(code)
            if price:
                sign = "+" if change >= 0 else ""
                c = Colors.GREEN if change >= 0 else Colors.RED
                print(f"{code:<15} {Colors.GREEN}{price:<10.3f} {c}{sign}{change:<9.3f} {sign}{percent:.2f}%{Colors.RESET}")
            else:
                print(f"{code:<15} {Colors.YELLOW}获取失败{Colors.RESET}")
        
        print(f"\n{Colors.MAGENTA}🔄 测试缓存机制...{Colors.RESET}")
        price2, _, _ = price_service.get_etf_price('510330.XSHG')
        print(f"   {Colors.CYAN}缓存命中: ¥{price2:.3f}{Colors.RESET}")
        
        print_ok()
    except Exception as e:
        print_fail()
        print(f"{Colors.RED}{e}{Colors.RESET}")
        traceback.print_exc()

# ==================== 2. 战略配置 ====================
def test_2_strategic_config():
    """2. 战略配置 - 核心配置"""
    print_title("2. 战略配置", "📊")
    
    try:
        from decimal import Decimal
        from app.services.config import StrategicConfig, ETFCategory
        
        config = StrategicConfig()
        assets = config.get_strategic_assets()
        tolerance = config.calculate_dynamic_tolerance()
        
        print(f"{Colors.MAGENTA}📈 战略资产配置:{Colors.RESET}")
        print_line()
        print(f"{Colors.BOLD}{'ETF':<15} {'名称':<12} {'目标':<8} {'容忍区间'}{Colors.RESET}")
        print_line()
        
        for a in assets:
            t = tolerance.get(a.etf_code, {})
            dev = t.get('deviation', a.target_weight * Decimal('0.1'))
            print(f"{a.etf_code:<15} {a.etf_name:<12} {a.target_weight:<8.1%} ±{dev:.1%}")
        
        equity = [a for a in assets if a.asset_category != ETFCategory.BOND_CASH]
        print(f"\n{Colors.CYAN}K因子: {config.K_FACTOR}  |  权益类ETF: {len(equity)}只{Colors.RESET}")
        print_ok()
    except Exception as e:
        print_fail()
        print(f"{Colors.RED}{e}{Colors.RESET}")
        traceback.print_exc()

# ==================== 3. 风险管理 ====================
def test_3_risk_management():
    """3. 风险管理 - 风险数据"""
    print_title("3. 风险管理", "🛡️")
    
    try:
        from decimal import Decimal
        from app.services.risk import DrawdownCalculator
        
        print(f"{Colors.MAGENTA}📉 回撤计算测试:{Colors.RESET}")
        current = Decimal('5000')
        peak = Decimal('6000')
        
        drawdown = DrawdownCalculator.calculate_equity_drawdown(current, peak)
        alert = DrawdownCalculator.check_drawdown_warning(drawdown)
        actions = DrawdownCalculator.get_risk_actions(alert, current)
        
        print(f"   当前价值: {Colors.GREEN}¥{current:,.2f}{Colors.RESET}")
        print(f"   历史高点: {Colors.GREEN}¥{peak:,.2f}{Colors.RESET}")
        print(f"   当前回撤: {Colors.RED}{float(drawdown):.1%}{Colors.RESET}")
        print(f"   预警等级: {Colors.YELLOW}{alert.value}{Colors.RESET}")
        print(f"   建议策略: {Colors.GREEN}{actions['invest_strategy']}{Colors.RESET}")
        print_ok()
    except Exception as e:
        print_fail()
        print(f"{Colors.RED}{e}{Colors.RESET}")
        traceback.print_exc()

# ==================== 4. 再平衡 ====================
def test_4_rebalancing():
    """4. 再平衡 - 计算逻辑"""
    print_title("4. 再平衡", "🔄")
    
    try:
        from decimal import Decimal
        from app.services.rebalancing import RebalancingCalculator
        
        holdings = [
            {'etf_code': '510330.XSHG', 'quantity': 1000, 'price': Decimal('4.20'), 'current_value': Decimal('4200')},
            {'etf_code': '159915.XSHE', 'quantity': 500, 'price': Decimal('1.50'), 'current_value': Decimal('750')},
        ]
        cash = Decimal('5000')
        
        print(f"{Colors.MAGENTA}🔢 阈值再平衡订单:{Colors.RESET}")
        orders = RebalancingCalculator.calculate_rebalancing_orders(holdings, cash, Decimal('0'), 'THRESHOLD')
        print(f"   生成订单数: {len(orders)}")
        for o in orders:
            action = "📥买入" if o['action'] == 'BUY' else "📤卖出"
            print(f"   {action} {o['etf_code']}: ¥{o['amount']:,.2f}")
        
        print(f"\n{Colors.MAGENTA}📅 年度再平衡订单:{Colors.RESET}")
        orders2 = RebalancingCalculator.calculate_rebalancing_orders(holdings, cash, Decimal('10000'), 'ANNUAL')
        print(f"   生成订单数: {len(orders2)}")
        print_ok()
    except Exception as e:
        print_fail()
        print(f"{Colors.RED}{e}{Colors.RESET}")
        traceback.print_exc()

# ==================== 5. 信号引擎 ====================
def test_5_signal_engine():
    """5. 信号引擎 - 业务触发"""
    print_title("5. 信号引擎", "📡")
    
    try:
        from app.services.signal import SignalDecisionEngine, TriggerSource
        
        print(f"{Colors.MAGENTA}📊 生成再平衡信号:{Colors.RESET}")
        sig = SignalDecisionEngine.generate_signal(
            TriggerSource.REBALANCE_CHECK,
            {'need_rebalance': True, 'etf_code': '510330.XSHG'}
        )
        print(f"   等级: {Colors.YELLOW}{sig['level']}{Colors.RESET}")
        print(f"   消息: {sig['message']}")
        
        print(f"\n{Colors.MAGENTA}📉 日终风险信号:{Colors.RESET}")
        sig2 = SignalDecisionEngine.generate_signal(
            TriggerSource.DAILY_CHECK,
            {'drawdown': 0.10, 'portfolio_value': 5000}
        )
        print(f"   等级: {Colors.YELLOW}{sig2['level']}{Colors.RESET}")
        print(f"   消息: {sig2['message']}")
        print_ok()
    except Exception as e:
        print_fail()
        print(f"{Colors.RED}{e}{Colors.RESET}")
        traceback.print_exc()

# ==================== 6. 网格策略 ====================
def test_6_grid_strategy():
    """6. 网格策略 - 高级功能"""
    print_title("6. 网格策略", "🎯")
    
    try:
        from app.services.grid import GridStrategyEngine, GridConfig, GridState
        
        print(f"{Colors.MAGENTA}📏 网格参数:{Colors.RESET}")
        print(f"   网格数量: {GridConfig.GRID_COUNT}")
        print(f"   价格范围: ±{float(GridConfig.PRICE_RANGE)*100:.0f}%")
        print(f"   破网阈值: {float(GridConfig.BROKEN_THRESHOLD)*100:.0f}%")
        
        print(f"\n{Colors.MAGENTA}🔄 网格状态:{Colors.RESET}")
        state = GridState('510330.XSHG', 4.0)
        print(f"   ETF: {state.etf_code}")
        print(f"   基准价: ¥{state.reference_price}")
        print(f"   状态: {state.status.value}")
        
        print(f"\n{Colors.MAGENTA}💥 破网检查:{Colors.RESET}")
        test_state = {'etf_code': '510330.XSHG', 'current_price': 4.8, 'reference_price': 4.0}
        broken = GridStrategyEngine.check_breakage(test_state)
        print(f"   价格偏离20%时: {'是' if broken else '否'}")
        print_ok()
    except Exception as e:
        print_fail()
        print(f"{Colors.RED}{e}{Colors.RESET}")
        traceback.print_exc()

# ==================== 7. 微信推送 ====================
def test_7_wechat_push():
    """7. 微信推送 - 通知确认"""
    print_title("7. 微信推送", "💬")
    
    try:
        from app.services.grid import WeChatPusher, MessageType
        
        pusher = WeChatPusher()
        print(f"   推送器: {Colors.GREEN}已初始化{Colors.RESET}")
        print(f"   启用状态: {Colors.GREEN}{'已启用' if pusher.enabled else '未启用'}{Colors.RESET}")
        
        print(f"\n{Colors.MAGENTA}📤 测试消息推送:{Colors.RESET}")
        r1 = pusher.push_message(MessageType.OBSERVE, {'message': '测试消息'})
        print(f"   观察信号: {'成功' if r1 else '跳过'}")
        
        r2 = pusher.push_risk_warning('YELLOW', 0.15)
        print(f"   风险预警: {'成功' if r2 else '跳过'}")
        
        r3 = pusher.push_rebalance_signal({'level': 'L2', 'message': '需要再平衡'})
        print(f"   再平衡信号: {'成功' if r3 else '跳过'}")
        print_ok()
    except Exception as e:
        print_fail()
        print(f"{Colors.RED}{e}{Colors.RESET}")
        traceback.print_exc()

# ==================== 8. 前端页面 ====================
def test_8_frontend():
    """8. 前端页面 - UI验证"""
    print_title("8. 前端页面", "🌐")
    
    try:
        print(f"{Colors.MAGENTA}📋 前端页面列表:{Colors.RESET}")
        pages = [
            ("Dashboard", "系统总览", "/"),
            ("Portfolio", "组合管理", "/portfolio"),
            ("RiskView", "风险管理", "/risk"),
            ("RebalanceView", "再平衡", "/rebalance"),
            ("GridView", "网格策略", "/grid"),
            ("SignalView", "信号引擎", "/signal"),
            ("Settings", "系统设置", "/settings"),
        ]
        print_line()
        for name, desc, path in pages:
            print(f"   {Colors.CYAN}{name:<15} {desc:<12} {path}{Colors.RESET}")
        print_line()
        print(f"\n{Colors.GREEN}✅ 访问 http://localhost:80 查看前端页面{Colors.RESET}")
        print_ok()
    except Exception as e:
        print_fail()
        print(f"{Colors.RED}{e}{Colors.RESET}")
        traceback.print_exc()

# ==================== 性能测试 ====================
def test_A_performance():
    """性能测试"""
    print_title("性能测试", "⚡")
    
    try:
        import time
        from app.services.portfolio import price_service
        from app.services.config import StrategicConfig
        
        config = StrategicConfig()
        etf_codes = [a.etf_code for a in config.get_strategic_assets()]
        
        print(f"测试目标: {len(etf_codes)} 个ETF\n")
        print(f"📊 性能基准测试开始...")
        
        total_time = 0.0
        total_calls = 0
        iterations = 3
        
        for i in range(iterations):
            start_time = time.time()
            prices = price_service.get_all_prices_batch(etf_codes)
            elapsed = time.time() - start_time
            
            total_time += elapsed
            total_calls += len(etf_codes)
            
            print(f"   迭代 {i+1}: {elapsed:.3f}s")
        
        avg_time = total_time / iterations
        avg_per_call = total_time / total_calls * 1000
        
        print(f"\n📈 性能统计:")
        print(f"   总耗时: {total_time:.3f}s")
        print(f"   平均每次: {avg_time:.3f}s")
        print(f"   单次获取: {avg_per_call:.2f}ms")
        print(f"   总调用数: {total_calls}")
        
        print_ok()
    except Exception as e:
        print_fail()
        print(f"{Colors.RED}{e}{Colors.RESET}")
        traceback.print_exc()

# ==================== 全部测试 ====================
def test_9_all():
    """运行全部测试"""
    print(f"\n{Colors.BOLD}{Colors.CYAN}{'=' * 68}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.CYAN}  🏆 {'运行全部功能测试':^52}  🏆{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.CYAN}{'=' * 68}{Colors.RESET}\n")
    
    test_1_price_service()
    test_2_strategic_config()
    test_3_risk_management()
    test_4_rebalancing()
    test_5_signal_engine()
    test_6_grid_strategy()
    test_7_wechat_push()
    test_portfolio_monitor()
    test_8_frontend()
    
    print(f"\n{Colors.BOLD}{Colors.CYAN}{'=' * 68}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.CYAN}  ✅ {'全部测试完成':^54}  ✅{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.CYAN}{'=' * 68}{Colors.RESET}\n")

def test_portfolio_monitor():
    """测试日终监控"""
    print_title("日终监控", "⏰")
    
    try:
        from datetime import date, datetime
        
        print(f"{Colors.MAGENTA}📅 测试监控时间检查:{Colors.RESET}")
        today = date.today()
        current_time = datetime.now()
        
        # 检查是否是日终时间（15:30后）
        is_check_time = current_time.hour >= 15 and current_time.minute >= 30
        print(f"   {Colors.CYAN}📅 今日日期: {Colors.BOLD}{today}{Colors.RESET}")
        print(f"   {Colors.CYAN}🕐 当前时间: {Colors.BOLD}{current_time.strftime('%H:%M')}{Colors.RESET}")
        print(f"   {Colors.CYAN}🔔 日终检查时间: {Colors.GREEN}{'是' if is_check_time else '否'}{Colors.RESET}")
        
        # 检查是否需要季度再平衡
        quarter = (today.month - 1) // 3 + 1
        print(f"\n{Colors.MAGENTA}📆 测试定时再平衡检查:{Colors.RESET}")
        print(f"   {Colors.CYAN}📅 当前季度: {Colors.BOLD}Q{quarter}{Colors.RESET}")
        print(f"   {Colors.CYAN}🔔 定时再平衡: {Colors.GREEN}季度/年度{Colors.RESET}")
        
        print_ok()
        
    except Exception as e:
        print_fail()
        print(f"{Colors.RED}{e}{Colors.RESET}")
        traceback.print_exc()

def run_test(option):
    """根据选项运行测试"""
    tests = {
        '1': test_1_price_service,
        '2': test_2_strategic_config,
        '3': test_3_risk_management,
        '4': test_4_rebalancing,
        '5': test_5_signal_engine,
        '6': test_6_grid_strategy,
        '7': test_7_wechat_push,
        '8': test_portfolio_monitor,
        '9': test_8_frontend,
        'p': test_A_performance,
        'P': test_A_performance,
        'a': test_9_all,
        'A': test_9_all,
    }
    
    if option in tests:
        tests[option]()
    elif option == '0':
        print(f"\n{Colors.CYAN}👋 再见!{Colors.RESET}\n")
        sys.exit(0)
    else:
        print(f"\n{Colors.RED}❌ 无效选项: {option}{Colors.RESET}\n")

def main():
    """主入口"""
    import sys
    
    # 支持命令行参数模式
    if len(sys.argv) > 1:
        run_test(sys.argv[1])
        return
    
    # 交互式模式
    while True:
        print_header()
        
        try:
            choice = input(f"{Colors.BOLD}{Colors.CYAN}请输入测试选项 [0-9, A, P]: {Colors.RESET}").strip()
            
            if choice == '0':
                print(f"\n{Colors.BOLD}{Colors.YELLOW}👋 退出测试工具{Colors.RESET}\n")
                break
            else:
                run_test(choice)
                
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

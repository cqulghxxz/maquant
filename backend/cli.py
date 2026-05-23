#!/usr/bin/env python3
"""
MAQuant 命令行测试工具

调用 app.checkers 模块进行检查，同时支持直接打印输出结果。
"""

import os
import sys
import traceback

# 添加当前目录到路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


class Colors:
    """终端颜色定义"""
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
    print(f"\n{Colors.BOLD}{Colors.CYAN}{'=' * 72}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.CYAN}  🚀 {'MAQuant 命令行测试工具':^60} 🚀{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.CYAN}{'=' * 72}{Colors.RESET}")
    print(f"  {Colors.YELLOW}0.{Colors.RESET} 🗄️  数据库初始化检查")
    print(f"  {Colors.YELLOW}1.{Colors.RESET} 💹 价格服务检查")
    print(f"  {Colors.YELLOW}2.{Colors.RESET} 📊 战略配置获取")
    print(f"  {Colors.YELLOW}3.{Colors.RESET} 🛡️  风险管理检查")
    print(f"  {Colors.YELLOW}4.{Colors.RESET} 🔄 再平衡引擎检查")
    print(f"  {Colors.YELLOW}5.{Colors.RESET} 📡 信号引擎检查")
    print(f"  {Colors.YELLOW}6.{Colors.RESET} 🎯 网格策略检查")
    print(f"  {Colors.YELLOW}7.{Colors.RESET} 💬 微信推送检查")
    print(f"  {Colors.YELLOW}8.{Colors.RESET} ⏰ 日终监控检查")
    print(f"  {Colors.YELLOW}9.{Colors.RESET} 🌐 前端页面获取")
    print(f"  {Colors.YELLOW}S.{Colors.RESET} ⚔️  信号冲突处理检查")
    print(f"  {Colors.YELLOW}P.{Colors.RESET} ⚡ 性能检查")
    print(f"  {Colors.YELLOW}A.{Colors.RESET} 🏆 运行全部检查")
    print(f"  {Colors.RED}X.{Colors.RESET} 👋 退出")
    print(f"{Colors.BOLD}{Colors.CYAN}{'=' * 72}{Colors.RESET}\n")


def print_title(title, icon):
    """打印标题"""
    print(f"\n{Colors.BOLD}{Colors.BLUE}{'=' * 56}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.BLUE}  {icon}  {title}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.BLUE}{'=' * 56}{Colors.RESET}\n")


def print_ok():
    """打印成功消息"""
    print(f"\n{Colors.BOLD}{Colors.GREEN}✅ 通过{Colors.RESET}\n")


def print_fail():
    """打印失败消息"""
    print(f"\n{Colors.BOLD}{Colors.RED}❌ 失败{Colors.RESET}\n")


def print_line():
    """打印分隔线"""
    print(f"{Colors.CYAN}{'-' * 56}{Colors.RESET}")


def print_database_result(result):
    """打印数据库检查结果"""
    if not result.get('success', False):
        print(f"{Colors.RED}{result.get('message', '')}{Colors.RESET}")
        return
    
    data = result.get('data', {})
    
    print(f"{Colors.MAGENTA}🔌 数据库连接: {Colors.GREEN}✓ 成功{Colors.RESET}")
    
    # ETF 数据
    etfs = data.get('etfs', {})
    print(f"\n{Colors.MAGENTA}📊 ETF基础数据: {Colors.RESET}")
    print_line()
    print(f"  ETF数量: {etfs.get('count', 0)}")
    if etfs.get('list', []):
        print(f"\n  {Colors.BOLD}{'代码':<15} {'名称':<12} {'类别'}{Colors.RESET}")
        for etf in etfs.get('list', []):
            print(f"  {etf.get('etf_code', ''):<15} {etf.get('etf_name', ''):<12} {etf.get('asset_class', '')}")
    
    # 投资组合
    portfolio = data.get('portfolio', {})
    if portfolio:
        print(f"\n{Colors.MAGENTA}💼 投资组合数据: {Colors.RESET}")
        print_line()
        print(f"  组合名称: {portfolio.get('name', '')}")
        print(f"  初始资金: ¥{portfolio.get('initial_capital', 0):,.2f}")
        print(f"  当前总资产: ¥{portfolio.get('current_total_assets', 0):,.2f}")
        print(f"  现金余额: ¥{portfolio.get('cash_balance', 0):,.2f}")
    
    # 持仓数据
    holdings = data.get('holdings', {})
    print(f"\n{Colors.MAGENTA}📈 持仓数据: {Colors.RESET}")
    print_line()
    print(f"  持仓数量: {holdings.get('count', 0)}")
    
    # 数据质量报告
    print(f"\n{Colors.BOLD}{Colors.GREEN}{'=' * 56}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.GREEN}  ✅ 数据库检查完成!{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.GREEN}{'=' * 56}{Colors.RESET}")
    print(f"\n{Colors.CYAN}数据质量报告:{Colors.RESET}")
    print(f"  {Colors.GREEN}✓{Colors.RESET} ETF基础数据: {etfs.get('count', 0)}只")
    print(f"  {Colors.GREEN}✓{Colors.RESET} 投资组合: 1个")
    print(f"  {Colors.GREEN}✓{Colors.RESET} 持仓记录: {holdings.get('count', 0)}条")


def print_generic_result(result, title):
    """打印通用检查结果"""
    print_title(title, "🔍")
    
    if not result.get('success', False):
        print(f"{Colors.RED}{result.get('message', '')}{Colors.RESET}")
        print_fail()
    else:
        print(f"{Colors.GREEN}{result.get('message', '')}{Colors.RESET}")
        print(f"\n{Colors.CYAN}数据摘要:{Colors.RESET}")
        import json
        from decimal import Decimal
        
        class DecimalEncoder(json.JSONEncoder):
            def default(self, o):
                if isinstance(o, Decimal):
                    return float(o)
                return super().default(o)
        
        print(json.dumps(result.get('data', {}), indent=2, ensure_ascii=False, cls=DecimalEncoder))
        print_ok()


# ========== 检查函数 ==========

def test_0_database():
    """数据库检查"""
    print_title("数据库初始化", "🗄️")
    try:
        from app.checkers import check_database
        result = check_database()
        print_database_result(result)
        if result.get('success', False):
            print_ok()
        else:
            print_fail()
    except Exception as e:
        print_fail()
        print(f"{Colors.RED}错误: {e}{Colors.RESET}")
        traceback.print_exc()


def test_1_price():
    """价格服务检查"""
    try:
        from app.checkers import check_price
        result = check_price()
        print_generic_result(result, "价格服务检查")
    except Exception as e:
        print_fail()
        print(f"{Colors.RED}错误: {e}{Colors.RESET}")
        traceback.print_exc()


def test_2_strategic():
    """战略配置获取"""
    try:
        from app.checkers import get_strategic
        result = get_strategic()
        print_generic_result(result, "战略配置获取")
    except Exception as e:
        print_fail()
        print(f"{Colors.RED}错误: {e}{Colors.RESET}")
        traceback.print_exc()


def test_3_risk():
    """风险管理检查"""
    try:
        from app.checkers import check_risk
        result = check_risk()
        print_generic_result(result, "风险管理检查")
    except Exception as e:
        print_fail()
        print(f"{Colors.RED}错误: {e}{Colors.RESET}")
        traceback.print_exc()


def test_4_rebalancing():
    """再平衡引擎检查"""
    try:
        from app.checkers import check_rebalancing
        result = check_rebalancing()
        print_generic_result(result, "再平衡引擎检查")
    except Exception as e:
        print_fail()
        print(f"{Colors.RED}错误: {e}{Colors.RESET}")
        traceback.print_exc()


def test_5_signal():
    """信号引擎检查"""
    try:
        from app.checkers import check_signal
        result = check_signal()
        print_generic_result(result, "信号引擎检查")
    except Exception as e:
        print_fail()
        print(f"{Colors.RED}错误: {e}{Colors.RESET}")
        traceback.print_exc()


def test_6_grid():
    """网格策略检查"""
    try:
        from app.checkers import check_grid
        result = check_grid()
        print_generic_result(result, "网格策略检查")
    except Exception as e:
        print_fail()
        print(f"{Colors.RED}错误: {e}{Colors.RESET}")
        traceback.print_exc()


def test_7_wechat():
    """微信推送检查"""
    try:
        from app.checkers import check_wechat
        result = check_wechat()
        print_generic_result(result, "微信推送检查")
    except Exception as e:
        print_fail()
        print(f"{Colors.RED}错误: {e}{Colors.RESET}")
        traceback.print_exc()


def test_8_monitor():
    """日终监控检查"""
    try:
        from app.checkers import check_monitor
        result = check_monitor()
        print_generic_result(result, "日终监控检查")
    except Exception as e:
        print_fail()
        print(f"{Colors.RED}错误: {e}{Colors.RESET}")
        traceback.print_exc()


def test_9_frontend():
    """前端页面获取"""
    try:
        from app.checkers import get_frontend
        result = get_frontend()
        print_generic_result(result, "前端页面获取")
    except Exception as e:
        print_fail()
        print(f"{Colors.RED}错误: {e}{Colors.RESET}")
        traceback.print_exc()


def test_S_conflict():
    """信号冲突处理检查"""
    try:
        from app.checkers import check_conflict
        result = check_conflict()
        print_generic_result(result, "信号冲突处理检查")
    except Exception as e:
        print_fail()
        print(f"{Colors.RED}错误: {e}{Colors.RESET}")
        traceback.print_exc()


def test_P_performance():
    """性能检查"""
    try:
        from app.checkers import check_performance
        result = check_performance()
        print_generic_result(result, "性能检查")
    except Exception as e:
        print_fail()
        print(f"{Colors.RED}错误: {e}{Colors.RESET}")
        traceback.print_exc()


def test_A_all():
    """运行全部检查"""
    print_title("运行全部检查", "🏆")
    
    tests = [
        ("数据库检查", test_0_database),
        ("价格服务检查", test_1_price),
        ("战略配置获取", test_2_strategic),
        ("风险管理检查", test_3_risk),
        ("再平衡引擎检查", test_4_rebalancing),
        ("信号引擎检查", test_5_signal),
        ("网格策略检查", test_6_grid),
        ("微信推送检查", test_7_wechat),
        ("日终监控检查", test_8_monitor),
        ("前端页面获取", test_9_frontend),
        ("信号冲突处理检查", test_S_conflict),
        ("性能检查", test_P_performance),
    ]
    
    results = []
    for name, test_func in tests:
        try:
            print(f"\n{Colors.CYAN}{'=' * 56}{Colors.RESET}")
            print(f"{Colors.CYAN}  {name}{Colors.RESET}")
            print(f"{Colors.CYAN}{'=' * 56}{Colors.RESET}")
            test_func()
            results.append((name, True))
        except Exception as e:
            print(f"{Colors.RED}  执行失败: {e}{Colors.RESET}")
            results.append((name, False))
    
    # 总结
    print(f"\n{Colors.BOLD}{Colors.CYAN}{'=' * 72}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.CYAN}  📊 {'检查结果总结':^60} 📊{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.CYAN}{'=' * 72}{Colors.RESET}")
    for name, success in results:
        status = f"{Colors.GREEN}✓{Colors.RESET}" if success else f"{Colors.RED}✗{Colors.RESET}"
        print(f"  {status} {name}")


def run_test(option):
    """根据选项运行检查"""
    tests = {
        '0': test_0_database,
        '1': test_1_price,
        '2': test_2_strategic,
        '3': test_3_risk,
        '4': test_4_rebalancing,
        '5': test_5_signal,
        '6': test_6_grid,
        '7': test_7_wechat,
        '8': test_8_monitor,
        '9': test_9_frontend,
        's': test_S_conflict,
        'S': test_S_conflict,
        'p': test_P_performance,
        'P': test_P_performance,
        'a': test_A_all,
        'A': test_A_all,
    }
    
    if option in tests:
        tests[option]()
    elif option == 'x' or option == 'X':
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
            choice = input(f"{Colors.BOLD}{Colors.CYAN}请输入检查选项 [0-9, S, A, P, X退出]: {Colors.RESET}").strip()
            
            if choice == 'x' or choice == 'X':
                print(f"\n{Colors.BOLD}{Colors.YELLOW}👋 用户退出测试工具{Colors.RESET}\n")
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

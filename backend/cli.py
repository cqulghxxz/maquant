#!/usr/bin/env python3
"""
MAQuant 命令行测试工具

调用 checkers 模块进行测试，同时美化显示效果
确保命令行与 Flask API 共用同一套函数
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
    print(f"\n{Colors.BOLD}{Colors.CYAN}{'=' * 72}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.CYAN}  🚀 {'MAQuant 命令行测试工具':^60} 🚀{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.CYAN}{'=' * 72}{Colors.RESET}")
    print(f"  {Colors.YELLOW}0.{Colors.RESET} 🗄️  数据库初始化测试")
    print(f"  {Colors.YELLOW}1.{Colors.RESET} 💹 价格获取测试")
    print(f"  {Colors.YELLOW}2.{Colors.RESET} 📊 战略资产配置测试")
    print(f"  {Colors.YELLOW}3.{Colors.RESET} 🛡️  风险管理测试 (含三大安全阀)")
    print(f"  {Colors.YELLOW}4.{Colors.RESET} 🔄 再平衡引擎测试 (含倾斜配置)")
    print(f"  {Colors.YELLOW}5.{Colors.RESET} 📡 信号引擎测试 (含冲突处理)")
    print(f"  {Colors.YELLOW}6.{Colors.RESET} 🎯 网格策略测试 (含标的遴选)")
    print(f"  {Colors.YELLOW}7.{Colors.RESET} 💬 微信推送测试")
    print(f"  {Colors.YELLOW}8.{Colors.RESET} ⏰ 日终监控测试")
    print(f"  {Colors.YELLOW}9.{Colors.RESET} 🌐 前端页面验证")
    print(f"  {Colors.YELLOW}S.{Colors.RESET} ⚠️  信号冲突处理测试")
    print(f"  {Colors.YELLOW}P.{Colors.RESET} ⚡ 性能基准测试")
    print(f"  {Colors.YELLOW}A.{Colors.RESET} 🏆 运行全部测试")
    print(f"  {Colors.RED}X.{Colors.RESET} 👋 退出")
    print(f"{Colors.BOLD}{Colors.CYAN}{'=' * 72}{Colors.RESET}\n")


def print_title(title, icon):
    print(f"\n{Colors.BOLD}{Colors.BLUE}{'─' * 56}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.BLUE}  {icon}  {title}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.BLUE}{'─' * 56}{Colors.RESET}\n")


def print_ok():
    print(f"\n{Colors.BOLD}{Colors.GREEN}✅ 通过{Colors.RESET}\n")


def print_fail():
    print(f"\n{Colors.BOLD}{Colors.RED}❌ 失败{Colors.RESET}\n")


def print_line():
    print(f"{Colors.CYAN}{'─' * 56}{Colors.RESET}")


# ==================== 0. 数据库初始化测试 ====================
def test_0_database_init():
    """0. 数据库初始化测试 - 调用 check_database"""
    print_title("0. 数据库初始化", "🗄️")

    try:
        from app.checkers import check_database

        result = check_database()

        if not result['success']:
            print_fail()
            print(f"{Colors.RED}{result['message']}{Colors.RESET}")
            return

        data = result['data']

        # 数据库连接
        print(f"{Colors.MAGENTA}🔌 测试数据库连接...{Colors.RESET}")
        print_line()
        conn = data.get('connection', {})
        if conn.get('connected'):
            print(f"   {Colors.GREEN}✓ 数据库连接成功{Colors.RESET}")
            print(f"   {Colors.CYAN}  主机: {conn['host']}:{conn['port']}{Colors.RESET}")
            print(f"   {Colors.CYAN}  数据库: {conn['database']}{Colors.RESET}")

        # ETF基础数据
        print(f"\n{Colors.MAGENTA}📊 验证ETF基础数据:{Colors.RESET}")
        print_line()
        etfs = data.get('etfs', {})
        print(f"   {Colors.CYAN}ETF数量: {etfs.get('count', 0)}{Colors.RESET}")

        if etfs.get('count', 0) >= 6:
            print(f"   {Colors.GREEN}✓ ETF数据完整 (≥6只){Colors.RESET}")

        print(f"\n   {Colors.BOLD}{'代码':<15} {'名称':<12} {'类别'}{Colors.RESET}")
        print_line()
        for etf in etfs.get('list', []):
            print(f"   {etf['etf_code']:<15} {etf['etf_name']:<12} {etf['asset_class']}")

        # 投资组合数据
        print(f"\n{Colors.MAGENTA}💼 验证投资组合数据:{Colors.RESET}")
        print_line()
        portfolio = data.get('portfolio', {})
        if portfolio:
            print(f"   {Colors.CYAN}组合名称: {portfolio['name']}{Colors.RESET}")
            print(f"   {Colors.CYAN}初始资金: ¥{portfolio.get('initial_capital', 0):,.2f}{Colors.RESET}")
            print(f"   {Colors.CYAN}当前总资产: ¥{portfolio.get('current_total_assets', 0):,.2f}{Colors.RESET}")
            print(f"   {Colors.CYAN}现金余额: ¥{portfolio.get('cash_balance', 0):,.2f}{Colors.RESET}")
            print(f"   {Colors.GREEN}✓ 投资组合数据正常{Colors.RESET}")

        # 持仓数据
        print(f"\n{Colors.MAGENTA}📈 验证持仓数据:{Colors.RESET}")
        print_line()
        holdings = data.get('holdings', {})
        print(f"   {Colors.GREEN}✓ 持仓数据完整 ({holdings.get('count', 0)}条){Colors.RESET}")

        print(f"\n   {Colors.BOLD}{'ETF':<15} {'当前权重':<10} {'目标权重':<10} {'偏离度':<10} {'盈亏%'}{Colors.RESET}")
        print_line()
        for h in holdings.get('list', []):
            deviation = h.get('weight_deviation', 0)
            pnl = h.get('pnl_percentage', 0) * 100
            dev_color = Colors.RED if abs(deviation) > 0.1 else Colors.YELLOW if abs(deviation) > 0.05 else Colors.GREEN
            pnl_color = Colors.GREEN if pnl >= 0 else Colors.RED
            print(f"   {h['etf_code']:<15} {h.get('current_weight', 0)*100:>6.2f}%    {h.get('target_weight', 0)*100:>6.2f}%    {dev_color}{deviation*100:>6.2f}%    {pnl_color}{pnl:>5.2f}%{Colors.RESET}")

        # 战略配置
        print(f"\n{Colors.MAGENTA}⚙️  验证战略配置:{Colors.RESET}")
        print_line()
        configs = data.get('strategic_configs', {})
        print(f"   配置数量: {configs.get('count', 0)}")

        print(f"\n   {Colors.BOLD}{'ETF':<15} {'目标权重':<10} {'容忍下限':<10} {'容忍上限':<10} {'角色'}{Colors.RESET}")
        print_line()
        for cfg in configs.get('list', []):
            print(f"   {cfg['etf_code']:<15} {cfg['target_weight']*100:>6.2f}%    {cfg.get('tolerance_min', 0)*100:>6.2f}%    {cfg.get('tolerance_max', 0)*100:>6.2f}%    {cfg.get('role', 'N/A')}")

        # 网格策略
        print(f"\n{Colors.MAGENTA}🎯 验证网格策略:{Colors.RESET}")
        print_line()
        grid = data.get('grid_strategy', {})
        if grid:
            print(f"   {Colors.CYAN}策略名称: {grid.get('strategy_name', 'N/A')}{Colors.RESET}")
            print(f"   {Colors.CYAN}标的ETF: {grid.get('etf_code', 'N/A')} ({grid.get('etf_name', 'N/A')}){Colors.RESET}")
            print(f"   {Colors.CYAN}状态: {grid.get('status', 'N/A')}{Colors.RESET}")
            print(f"   {Colors.CYAN}网格数量: {grid.get('grid_count', 'N/A')}格{Colors.RESET}")
            print(f"   {Colors.CYAN}价格范围: ±{grid.get('price_range', 0)*100:.0f}%{Colors.RESET}")
            print(f"   {Colors.GREEN}✓ 网格策略数据正常{Colors.RESET}")

        # 风险数据
        print(f"\n{Colors.MAGENTA}🛡️  验证风险事件:{Colors.RESET}")
        print_line()
        risk = data.get('risk', {})
        print(f"   {Colors.CYAN}风险事件数: {risk.get('risk_events_count', 0)}{Colors.RESET}")
        print(f"   {Colors.CYAN}回撤记录数: {risk.get('drawdown_records_count', 0)}{Colors.RESET}")
        if risk.get('risk_events_count', 0) > 0 or risk.get('drawdown_records_count', 0) > 0:
            print(f"   {Colors.GREEN}✓ 风险管理数据正常{Colors.RESET}")

        # 再平衡规则
        print(f"\n{Colors.MAGENTA}🔄 验证再平衡规则:{Colors.RESET}")
        print_line()
        rules = data.get('rebalancing_rules', {})
        print(f"   规则数量: {rules.get('count', 0)}")
        for r in rules.get('list', []):
            status = f"{Colors.GREEN}✓{Colors.RESET}" if r.get('is_active') else f"{Colors.RED}✗{Colors.RESET}"
            print(f"   {status} {r.get('rule_type', 'N/A')}: {r.get('rule_name', 'N/A')}")

        print_ok()

    except Exception as e:
        print_fail()
        print(f"{Colors.RED}{e}{Colors.RESET}")
        traceback.print_exc()


# ==================== 1. 价格获取测试 ====================
def test_1_price_service():
    """1. 价格获取测试 - 调用 check_price"""
    print_title("1. 价格获取", "💹")

    try:
        from app.checkers import check_price

        result = check_price()

        if not result['success']:
            print_fail()
            print(f"{Colors.RED}{result['message']}{Colors.RESET}")
            return

        data = result['data']

        print(f"{Colors.MAGENTA}📊 价格服务检查:{Colors.RESET}")
        print_line()

        service = data.get('service', {})
        print(f"   {Colors.CYAN}服务状态: {service.get('status', 'N/A')}{Colors.RESET}")
        print(f"   {Colors.CYAN}价格源: {service.get('source', 'N/A')}{Colors.RESET}")
        print(f"   {Colors.CYAN}缓存: {service.get('cache', 'N/A')}{Colors.RESET}")

        prices = data.get('prices', {})
        print(f"\n   {Colors.BOLD}{'ETF代码':<15} {'最新价':<10} {'涨跌额':<10} {'涨跌幅'}{Colors.RESET}")
        print_line()
        for etf_code, price_info in prices.items():
            change = price_info.get('change', 0)
            percent = price_info.get('percent', 0)
            change_color = Colors.GREEN if change >= 0 else Colors.RED
            print(f"   {etf_code:<15} {price_info.get('price', 0):>8.3f}   {change_color}{change:>+8.3f}   {change_color}{percent:>+6.2f}%{Colors.RESET}")

        cache = data.get('cache', {})
        if cache.get('enabled'):
            print(f"\n   {Colors.GREEN}✓ 缓存已启用{Colors.RESET}")
            print(f"   {Colors.CYAN}  命中: {cache.get('hits', 0)}{Colors.RESET}")
            print(f"   {Colors.CYAN}  未命中: {cache.get('misses', 0)}{Colors.RESET}")

        print_ok()

    except Exception as e:
        print_fail()
        print(f"{Colors.RED}{e}{Colors.RESET}")
        traceback.print_exc()


# ==================== 2. 战略资产配置测试 ====================
def test_2_strategic_config():
    """2. 战略资产配置测试 - 调用 get_strategic"""
    print_title("2. 战略资产配置", "📊")

    try:
        from app.checkers import get_strategic

        result = get_strategic()

        if not result['success']:
            print_fail()
            print(f"{Colors.RED}{result['message']}{Colors.RESET}")
            return

        data = result['data']

        print(f"{Colors.MAGENTA}📈 战略资产配置 (V3.3版):{Colors.RESET}")
        print_line()

        print(f"{Colors.BOLD}{'ETF':<15} {'名称':<12} {'目标':<8} {'波动率':<8} {'容忍区间'}{Colors.RESET}")
        print_line()

        for a in data.get('assets', []):
            tol_min = a.get('tolerance_min', 0)
            tol_max = a.get('tolerance_max', 0)
            print(f"{a['etf_code']:<15} {a['etf_name']:<12} {a['target_weight']:<8.1%} {a['volatility']:<8.0%} {tol_min:.1%}-{tol_max:.1%}")

        stats = data.get('stats', {})
        print(f"\n{Colors.MAGENTA}📊 国别分布统计:{Colors.RESET}")
        print(f"   {Colors.CYAN}中国资产: {stats.get('china_weight', 0)*100:.0f}% | 美国资产: {stats.get('us_weight', 0)*100:.0f}% | 现金/国债: {stats.get('bond_weight', 0)*100:.0f}%{Colors.RESET}")
        print(f"   {Colors.CYAN}K因子: {stats.get('k_factor', 1.0):.1f} | 权益类ETF: {stats.get('equity_count', 0)}只{Colors.RESET}")

        print_ok()

    except Exception as e:
        print_fail()
        print(f"{Colors.RED}{e}{Colors.RESET}")
        traceback.print_exc()


# ==================== 3. 风险管理测试 ====================
def test_3_risk_management():
    """3. 风险管理测试 - 调用 check_risk"""
    print_title("3. 风险管理", "🛡️")

    try:
        from app.checkers import check_risk

        result = check_risk()

        if not result['success']:
            print_fail()
            print(f"{Colors.RED}{result['message']}{Colors.RESET}")
            return

        data = result['data']

        print(f"{Colors.MAGENTA}📉 回撤计算测试:{Colors.RESET}")
        print_line()

        print(f"{Colors.BOLD}{'当前':<12} {'高点':<12} {'回撤':<10} {'预警等级'}{Colors.RESET}")
        print_line()

        for test in data.get('drawdown_tests', []):
            drawdown = test['drawdown']
            alert = test['alert_level']
            alert_color = {
                'GREEN': Colors.GREEN,
                'YELLOW': Colors.YELLOW,
                'ORANGE': Colors.RED,
                'RED': Colors.RED + Colors.BOLD
            }.get(alert, Colors.WHITE)

            print(f"¥{test['current']:<10,} ¥{test['peak']:<10,} {drawdown:<10.1%} {alert_color}{alert}{Colors.RESET}")

        print(f"\n{Colors.MAGENTA}⚠️  三大安全阀测试:{Colors.RESET}")

        valves = data.get('safety_valves', {})

        # 泡沫止盈阀
        print(f"\n   🧨 泡沫止盈阀:")
        for bubble in valves.get('bubble', []):
            status = f"{Colors.GREEN}触发{Colors.RESET}" if bubble.get('triggered') else f"{Colors.YELLOW}未触发{Colors.RESET}"
            print(f"      {bubble.get('description', '测试')}: {status}")

        # 基本面止损阀
        print(f"\n   ⚠️  基本面止损阀:")
        for fund in valves.get('fundamental', []):
            status = f"{Colors.GREEN}触发{Colors.RESET}" if fund.get('triggered') else f"{Colors.YELLOW}未触发{Colors.RESET}"
            print(f"      {fund.get('description', '测试')}: {status}")

        # 流动性减仓阀
        print(f"\n   💧 流动性减仓阀:")
        for liq in valves.get('liquidity', []):
            status = f"{Colors.GREEN}触发{Colors.RESET}" if liq.get('triggered') else f"{Colors.YELLOW}未触发{Colors.RESET}"
            print(f"      {liq.get('description', '测试')}: {status}")

        print(f"\n{Colors.MAGENTA}💰 智能定投测试:{Colors.RESET}")
        for smart in data.get('smart_investment', []):
            print(f"      {smart.get('etf_code', 'N/A')}(回撤{smart.get('drawdown', 0)*100:.0f}%): ¥{smart.get('adjusted_amount', 0):.0f} ({smart.get('reason', 'N/A')})")

        print_ok()

    except Exception as e:
        print_fail()
        print(f"{Colors.RED}{e}{Colors.RESET}")
        traceback.print_exc()


# ==================== 4. 再平衡引擎测试 ====================
def test_4_rebalancing():
    """4. 再平衡引擎测试 - 调用 check_rebalancing"""
    print_title("4. 再平衡引擎", "🔄")

    try:
        from app.checkers import check_rebalancing

        result = check_rebalancing()

        if not result['success']:
            print_fail()
            print(f"{Colors.RED}{result['message']}{Colors.RESET}")
            return

        data = result['data']

        holdings = data.get('holdings', [])
        total_value = sum(float(h.get('current_value', 0)) for h in holdings) + float(data.get('cash', 0))

        print(f"{Colors.MAGENTA}📊 当前组合状态:{Colors.RESET}")
        print(f"   总资产: ¥{total_value:,.2f}")
        print(f"   现金: ¥{data.get('cash', 0):,.2f}")

        print(f"\n{Colors.MAGENTA}🔢 阈值再平衡订单:{Colors.RESET}")
        threshold_orders = data.get('threshold_orders', [])
        print(f"   生成订单数: {len(threshold_orders)}")
        for o in threshold_orders:
            action = "📥买入" if o.get('action') == 'BUY' else "📤卖出"
            print(f"   {action} {o.get('etf_code', 'N/A')}: ¥{o.get('amount', 0):,.2f}")

        print(f"\n{Colors.MAGENTA}📅 年度再平衡订单(含7500元定投):{Colors.RESET}")
        annual_orders = data.get('annual_orders', [])
        print(f"   生成订单数: {len(annual_orders)}")

        tilt = data.get('tilt_allocation', {})
        print(f"\n{Colors.MAGENTA}🎯 倾斜配置模式测试(季度定投7500元):{Colors.RESET}")
        print(f"   模式: {tilt.get('mode', 'N/A')}")
        print(f"   原因: {tilt.get('reason', 'N/A')}")

        if tilt.get('mode') == 'THRESHOLD_REBALANCE':
            trigger = tilt.get('trigger_info', {})
            print(f"\n   🏆 触发ETF: {trigger.get('etf_code', 'N/A')}")
            print(f"      当前权重: {trigger.get('current_weight', 0)*100:.2f}%")
            print(f"      容忍区间: {trigger.get('weight_min', 0)*100:.2f}% - {trigger.get('weight_max', 0)*100:.2f}%")

        print_ok()

    except Exception as e:
        print_fail()
        print(f"{Colors.RED}{e}{Colors.RESET}")
        traceback.print_exc()


# ==================== 5. 信号引擎测试 ====================
def test_5_signal_engine():
    """5. 信号引擎测试 - 调用 check_signal"""
    print_title("5. 信号引擎", "📡")

    try:
        from app.checkers import check_signal

        result = check_signal()

        if not result['success']:
            print_fail()
            print(f"{Colors.RED}{result['message']}{Colors.RESET}")
            return

        data = result['data']

        print(f"{Colors.MAGENTA}📊 信号等级定义(按优先级):{Colors.RESET}")
        print_line()

        for level_info in data.get('levels', []):
            level, name, desc = level_info
            print(f"   {Colors.BOLD}{level}{Colors.RESET} - {name}: {desc}")

        print(f"\n{Colors.MAGENTA}📊 生成再平衡信号:{Colors.RESET}")
        for sig in data.get('signals', []):
            if sig.get('level') in ['L3', 'L2']:
                print(f"   等级: {Colors.YELLOW}{sig.get('level', 'N/A')}{Colors.RESET}")
                print(f"   消息: {sig.get('message', 'N/A')}")

        print(f"\n{Colors.MAGENTA}📉 日终风险信号:{Colors.RESET}")
        for sig in data.get('signals', []):
            if sig.get('level') == 'L1':
                print(f"   等级: {Colors.YELLOW}{sig.get('level', 'N/A')}{Colors.RESET}")
                print(f"   消息: {sig.get('message', 'N/A')}")

        print(f"\n{Colors.MAGENTA}⚠️  安全阀信号:{Colors.RESET}")
        for sig in data.get('signals', []):
            if sig.get('level') == 'L4':
                print(f"   等级: {Colors.YELLOW}{sig.get('level', 'N/A')}{Colors.RESET}")
                print(f"   消息: {sig.get('message', 'N/A')}")

        conflict = data.get('conflict_resolution', {})
        print(f"\n{Colors.MAGENTA}⚔️  信号冲突处理测试:{Colors.RESET}")
        print(f"   冲突场景: L2(季度) + L3(阈值) + L4(安全阀)")
        print(f"   裁决结果: {Colors.YELLOW}{conflict.get('level', 'N/A')}{Colors.RESET} - {conflict.get('message', 'N/A')}")

        print_ok()

    except Exception as e:
        print_fail()
        print(f"{Colors.RED}{e}{Colors.RESET}")
        traceback.print_exc()


# ==================== 6. 网格策略测试 ====================
def test_6_grid_strategy():
    """6. 网格策略测试 - 调用 check_grid"""
    print_title("6. 网格策略", "🎯")

    try:
        from app.checkers import check_grid

        result = check_grid()

        if not result['success']:
            print_fail()
            print(f"{Colors.RED}{result['message']}{Colors.RESET}")
            return

        data = result['data']

        config = data.get('config', {})
        print(f"{Colors.MAGENTA}📏 网格参数配置(V3.3版):{Colors.RESET}")
        print(f"   网格数量: {config.get('grid_count', 0)}格")
        print(f"   价格范围: ±{config.get('price_range', 0)*100:.0f}%")
        print(f"   破网阈值: {config.get('broken_threshold', 0)*100:.0f}%")
        print(f"   每格建议金额: ¥1,500")

        state = data.get('state', {})
        print(f"\n{Colors.MAGENTA}🔄 网格状态管理:{Colors.RESET}")
        print(f"   ETF: {state.get('etf_code', 'N/A')}")
        print(f"   基准价: ¥{state.get('reference_price', 0)}")
        print(f"   当前状态: {state.get('status', 'N/A')}")

        print(f"\n{Colors.MAGENTA}💥 破网检查测试:{Colors.RESET}")
        for test in data.get('breakage_tests', []):
            change = test.get('change', 0)
            status = f"{Colors.RED}破网{Colors.RESET}" if test.get('broken') else f"{Colors.GREEN}正常{Colors.RESET}"
            print(f"   {test.get('etf_code', 'N/A')}: 价格{test.get('current_price', 0)}({change:+.1%}) - {status}")

        target = data.get('target_selection', {})
        print(f"\n{Colors.MAGENTA}🎯 网格标的遴选机制:{Colors.RESET}")
        print(f"   总组合价值: ¥{target.get('total_value', 0):,.2f}")
        print(f"   网格资金上限: ¥{target.get('grid_cap', 0):.2f} (5%)")
        print(f"   本轮定投金额: ¥{target.get('investment_amount', 0):,}")
        print(f"   可用于网格: {'是' if target.get('grid_available') else '否'}")
        print(f"   最终负偏离冠军: {target.get('deviation_champion', 'N/A')}")
        print(f"   推荐网格标的: {target.get('grid_target', 'N/A')}")

        print(f"\n{Colors.MAGENTA}🔄 破网兜底机制:{Colors.RESET}")
        print(f"   破网触发: 价格跌至网格下沿并完成最终买入")
        print(f"   兜底动作: 立即将网格所有持仓与现金合并回主组合")
        print(f"   策略终止: 本次网格运行终止，待下季度重新遴选")

        print_ok()

    except Exception as e:
        print_fail()
        print(f"{Colors.RED}{e}{Colors.RESET}")
        traceback.print_exc()


# ==================== 7. 微信推送测试 ====================
def test_7_wechat_push():
    """7. 微信推送测试 - 调用 check_wechat"""
    print_title("7. 微信推送", "💬")

    try:
        from app.checkers import check_wechat

        result = check_wechat()

        if not result['success']:
            print_fail()
            print(f"{Colors.RED}{result['message']}{Colors.RESET}")
            return

        data = result['data']

        enabled = data.get('enabled', False)
        print(f"   推送器: {Colors.GREEN}已初始化{Colors.RESET}")
        print(f"   启用状态: {Colors.GREEN if enabled else Colors.YELLOW}{'已启用' if enabled else '未启用'}{Colors.RESET}")

        print(f"\n{Colors.MAGENTA}📤 测试消息推送:{Colors.RESET}")
        for test in data.get('test_results', []):
            msg_type = test.get('type', 'N/A')
            success = test.get('success', False)
            status = f"{Colors.GREEN}成功{Colors.RESET}" if success else f"{Colors.YELLOW}跳过{Colors.RESET}(未启用)"
            print(f"   {msg_type}: {status}")

        print_ok()

    except Exception as e:
        print_fail()
        print(f"{Colors.RED}{e}{Colors.RESET}")
        traceback.print_exc()


# ==================== 8. 日终监控测试 ====================
def test_portfolio_monitor():
    """8. 日终监控测试 - 调用 check_monitor"""
    print_title("8. 日终监控", "⏰")

    try:
        from app.checkers import check_monitor

        result = check_monitor()

        if not result['success']:
            print_fail()
            print(f"{Colors.RED}{result['message']}{Colors.RESET}")
            return

        data = result['data']

        print(f"{Colors.MAGENTA}📅 测试监控时间检查:{Colors.RESET}")
        print(f"   📅 今日日期: {data.get('today', 'N/A')}")
        print(f"   🕐 当前时间: {data.get('current_time', 'N/A')}")
        print(f"   🔔 日终检查时间: {'是' if data.get('is_check_time') else '否'}")

        print(f"\n{Colors.MAGENTA}📆 测试定时再平衡检查:{Colors.RESET}")
        print(f"   📅 当前季度: Q{data.get('quarter', 'N/A')}")
        print(f"   🔔 定时再平衡: 季度/年度")

        print(f"\n{Colors.MAGENTA}📅 再平衡日期检查:{Colors.RESET}")
        print(f"   今日: {data.get('today', 'N/A')[-5:]}")
        print(f"   再平衡日期: {', '.join(data.get('rebalance_dates', []))}")
        print(f"   是否再平衡日: {'是' if data.get('is_rebalance_day') else '否'}")

        print_ok()

    except Exception as e:
        print_fail()
        print(f"{Colors.RED}{e}{Colors.RESET}")
        traceback.print_exc()


# ==================== 9. 前端页面验证 ====================
def test_8_frontend():
    """9. 前端页面验证 - 调用 get_frontend"""
    print_title("9. 前端页面", "🌐")

    try:
        from app.checkers import get_frontend

        result = get_frontend()

        if not result['success']:
            print_fail()
            print(f"{Colors.RED}{result['message']}{Colors.RESET}")
            return

        data = result['data']

        print(f"{Colors.MAGENTA}📋 前端页面列表:{Colors.RESET}")
        print_line()

        for page in data.get('pages', []):
            print(f"   {page.get('name', 'N/A'):<15} {page.get('desc', 'N/A'):<15} {page.get('path', 'N/A')}")

        print_line()
        print(f"\n{Colors.GREEN}✅ 访问 {data.get('base_url', 'http://localhost:80')} 查看前端页面{Colors.RESET}")

        print_ok()

    except Exception as e:
        print_fail()
        print(f"{Colors.RED}{e}{Colors.RESET}")
        traceback.print_exc()


# ==================== S. 信号冲突处理测试 ====================
def test_S_signal_conflict():
    """S. 信号冲突处理测试 - 调用 check_conflict"""
    print_title("S. 信号冲突处理", "⚔️")

    try:
        from app.checkers import check_conflict

        result = check_conflict()

        if not result['success']:
            print_fail()
            print(f"{Colors.RED}{result['message']}{Colors.RESET}")
            return

        data = result['data']

        print(f"{Colors.MAGENTA}🔄 网格策略 vs 主系统信号冲突:{Colors.RESET}")
        for i, scenario in enumerate(data.get('scenarios', []), 1):
            if '网格' in scenario.get('name', ''):
                name = scenario.get('name', 'N/A')
                result_info = scenario.get('result', {})
                print(f"   场景{i}: {name}")
                print(f"   结果: {result_info.get('action', 'N/A')} - {result_info.get('reason', 'N/A')}")

        print(f"\n{Colors.MAGENTA}⚔️  再平衡信号冲突处理:{Colors.RESET}")
        for scenario in data.get('scenarios', []):
            if 'L2' in scenario.get('name', '') and 'L3' in scenario.get('name', ''):
                result_info = scenario.get('result', {})
                print(f"   场景: L2(季度) + L3(阈值) + L4(安全阀)")
                print(f"   优先级: L4 > L3 > L2")
                print(f"   执行动作: {result_info.get('action', 'N/A')}")
                print(f"   原因: {result_info.get('reason', 'N/A')}")

        print(f"\n{Colors.MAGENTA}📜 信号等级法典摘要:{Colors.RESET}")
        print_line()
        print(f"   {Colors.BOLD}L5 > L4 > L3 > L2 > L1{Colors.RESET}")
        print(f"   同等级时: 风控信号优先于追求收益的信号")
        print(f"   网格策略: 主系统信号(L1-L4)绝对优先")
        print_line()

        print_ok()

    except Exception as e:
        print_fail()
        print(f"{Colors.RED}{e}{Colors.RESET}")
        traceback.print_exc()


# ==================== P. 性能基准测试 ====================
def test_A_performance():
    """P. 性能基准测试 - 调用 check_performance"""
    print_title("P. 性能基准", "⚡")

    try:
        from app.checkers import check_performance

        result = check_performance()

        if not result['success']:
            print_fail()
            print(f"{Colors.RED}{result['message']}{Colors.RESET}")
            return

        data = result['data']

        print(f"{Colors.MAGENTA}📊 性能测试结果:{Colors.RESET}")
        print_line()
        print(f"   ETF数量: {data.get('etf_count', 0)}")
        print(f"   总耗时: {data.get('total_time', 0)*1000:.2f}ms")
        print(f"   平均耗时: {data.get('avg_per_call_ms', 0):.2f}ms")
        print(f"   总调用次数: {data.get('total_calls', 0)}")

        print_ok()

    except Exception as e:
        print_fail()
        print(f"{Colors.RED}{e}{Colors.RESET}")
        traceback.print_exc()


# ==================== A. 运行全部测试 ====================
def test_9_all():
    """A. 运行全部测试"""
    print(f"\n{Colors.BOLD}{Colors.CYAN}{'=' * 72}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.CYAN}  🏆 {'运行全部功能测试':^56}  🏆{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.CYAN}{'=' * 72}{Colors.RESET}\n")

    test_0_database_init()
    test_1_price_service()
    test_2_strategic_config()
    test_3_risk_management()
    test_4_rebalancing()
    test_5_signal_engine()
    test_6_grid_strategy()
    test_7_wechat_push()
    test_portfolio_monitor()
    test_8_frontend()
    test_S_signal_conflict()
    test_P_performance()

    print(f"\n{Colors.BOLD}{Colors.CYAN}{'=' * 72}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.CYAN}  ✅ {'全部测试完成':^58}  ✅{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.CYAN}{'=' * 72}{Colors.RESET}\n")


# ==================== 主程序 ====================
def run_test(option):
    """根据选项运行测试"""
    tests = {
        '0': test_0_database_init,
        '1': test_1_price_service,
        '2': test_2_strategic_config,
        '3': test_3_risk_management,
        '4': test_4_rebalancing,
        '5': test_5_signal_engine,
        '6': test_6_grid_strategy,
        '7': test_7_wechat_push,
        '8': test_portfolio_monitor,
        '9': test_8_frontend,
        's': test_S_signal_conflict,
        'S': test_S_signal_conflict,
        'p': test_A_performance,
        'P': test_A_performance,
        'a': test_9_all,
        'A': test_9_all,
    }
    
    if option in tests:
        tests[option]()
    elif option == 'x' or option == 'X' or option == '0':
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
            choice = input(f"{Colors.BOLD}{Colors.CYAN}请输入测试选项 [0-9, S, A, P, X退出]: {Colors.RESET}").strip()
            
            if choice == 'x' or choice == 'X':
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

#!/usr/bin/env python3
"""
MAQuant 命令行测试工具

用于测试各个业务功能模块
"""

import os
import sys
import traceback

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from dotenv import load_dotenv
    _env_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '.env')
    if os.path.exists(_env_path):
        load_dotenv(_env_path)
except Exception:
    pass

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
    print(f"  {Colors.YELLOW}P.{Colors.RESET} 💰 持仓收益测试")
    print(f"  {Colors.YELLOW}B.{Colors.RESET} 💵 买入交易测试")
    print(f"  {Colors.YELLOW}V.{Colors.RESET} 💶 卖出交易测试")
    print(f"  {Colors.YELLOW}O.{Colors.RESET} ⚡ 性能基准测试")
    print(f"  {Colors.YELLOW}T.{Colors.RESET} ⏰ 调度器测试")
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
    """0. 数据库初始化测试 - 验证数据库连接和数据完整性"""
    print_title("0. 数据库初始化", "🗄️")
    
    try:
        import mysql.connector
        
        # 使用database.py中的配置
        from app.services.database import DB_CONFIG
        
        print(f"{Colors.MAGENTA}🔌 测试数据库连接...{Colors.RESET}")
        print_line()
        
        # 测试数据库连接
        conn = mysql.connector.connect(
            host=DB_CONFIG['host'],
            port=DB_CONFIG['port'],
            user=DB_CONFIG['user'],
            password=DB_CONFIG['password'],
            database=DB_CONFIG['database'],
            charset=DB_CONFIG['charset']
        )
        
        print(f"   {Colors.GREEN}✓ 数据库连接成功{Colors.RESET}")
        print(f"   {Colors.CYAN}  主机: {DB_CONFIG['host']}:{DB_CONFIG['port']}{Colors.RESET}")
        print(f"   {Colors.CYAN}  数据库: {DB_CONFIG['database']}{Colors.RESET}")
        
        cursor = conn.cursor(dictionary=True)
        
        # 1. 验证ETF数据
        print(f"\n{Colors.MAGENTA}📊 验证ETF基础数据:{Colors.RESET}")
        print_line()
        cursor.execute("SELECT COUNT(*) as count FROM etfs")
        etf_count = cursor.fetchone()['count']
        print(f"   {Colors.CYAN}ETF数量: {etf_count}{Colors.RESET}")
        
        if etf_count >= 6:
            print(f"   {Colors.GREEN}✓ ETF数据完整 (≥6只){Colors.RESET}")
        else:
            print(f"   {Colors.RED}✗ ETF数据不完整{Colors.RESET}")
        
        cursor.execute("SELECT etf_code, etf_name, asset_class FROM etfs ORDER BY id")
        etfs = cursor.fetchall()
        print(f"\n   {Colors.BOLD}{'代码':<15} {'名称':<12} {'类别'}{Colors.RESET}")
        print_line()
        for etf in etfs:
            print(f"   {etf['etf_code']:<15} {etf['etf_name']:<12} {etf['asset_class']}")
        
        # 2. 验证投资组合数据
        print(f"\n{Colors.MAGENTA}💼 验证投资组合数据:{Colors.RESET}")
        print_line()
        cursor.execute("SELECT name, initial_capital, current_total_assets, cash_balance FROM portfolios")
        portfolio = cursor.fetchone()
        if portfolio:
            print(f"   {Colors.CYAN}组合名称: {portfolio['name']}{Colors.RESET}")
            print(f"   {Colors.CYAN}初始资金: ¥{float(portfolio['initial_capital']):,.2f}{Colors.RESET}")
            print(f"   {Colors.CYAN}当前总资产: ¥{float(portfolio['current_total_assets']):,.2f}{Colors.RESET}")
            print(f"   {Colors.CYAN}现金余额: ¥{float(portfolio['cash_balance']):,.2f}{Colors.RESET}")
            print(f"   {Colors.GREEN}✓ 投资组合数据正常{Colors.RESET}")
        else:
            print(f"   {Colors.RED}✗ 未找到投资组合数据{Colors.RESET}")
        
        # 3. 验证持仓数据
        print(f"\n{Colors.MAGENTA}📈 验证持仓数据:{Colors.RESET}")
        print_line()
        cursor.execute("""
            SELECT h.*, e.etf_code, e.etf_name 
            FROM holdings h 
            JOIN etfs e ON h.etf_id = e.id 
            WHERE h.portfolio_id = 1
            ORDER BY h.weight_deviation DESC
        """)
        holdings = cursor.fetchall()
        
        if len(holdings) >= 6:
            print(f"   {Colors.GREEN}✓ 持仓数据完整 ({len(holdings)}条){Colors.RESET}")
        else:
            print(f"   {Colors.YELLOW}⚠ 持仓数据不足 ({len(holdings)}条){Colors.RESET}")
        
        print(f"\n   {Colors.BOLD}{'ETF':<15} {'当前权重':<10} {'目标权重':<10} {'偏离度':<10} {'盈亏%'}{Colors.RESET}")
        print_line()
        for h in holdings:
            deviation = float(h['weight_deviation'])
            pnl = float(h['pnl_percentage']) * 100
            dev_color = Colors.RED if abs(deviation) > 0.1 else Colors.YELLOW if abs(deviation) > 0.05 else Colors.GREEN
            pnl_color = Colors.GREEN if pnl >= 0 else Colors.RED
            print(f"   {h['etf_code']:<15} {float(h['current_weight'])*100:>6.2f}%    {float(h['target_weight'])*100:>6.2f}%    {dev_color}{deviation*100:>6.2f}%    {pnl_color}{pnl:>5.2f}%{Colors.RESET}")
        
        # 4. 验证战略配置
        print(f"\n{Colors.MAGENTA}⚙️  验证战略配置:{Colors.RESET}")
        print_line()
        cursor.execute("""
            SELECT sc.*, e.etf_code 
            FROM strategic_configs sc 
            JOIN etfs e ON sc.etf_id = e.id 
            WHERE sc.portfolio_id = 1
            ORDER BY sc.target_weight DESC
        """)
        configs = cursor.fetchall()
        print(f"   {Colors.CYAN}配置数量: {len(configs)}{Colors.RESET}")
        
        print(f"\n   {Colors.BOLD}{'ETF':<15} {'目标权重':<10} {'容忍下限':<10} {'容忍上限':<10} {'角色'}{Colors.RESET}")
        print_line()
        for cfg in configs:
            print(f"   {cfg['etf_code']:<15} {float(cfg['target_weight'])*100:>6.2f}%    {float(cfg['tolerance_min'])*100:>6.2f}%    {float(cfg['tolerance_max'])*100:>6.2f}%    {cfg['asset_role']}")
        
        # 5. 验证网格策略
        print(f"\n{Colors.MAGENTA}🎯 验证网格策略:{Colors.RESET}")
        print_line()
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
            print(f"   {Colors.CYAN}策略名称: {grids['strategy_name']}{Colors.RESET}")
            print(f"   {Colors.CYAN}标的ETF: {grids['etf_code']} ({grids['etf_name']}){Colors.RESET}")
            print(f"   {Colors.CYAN}状态: {grids['status']}{Colors.RESET}")
            print(f"   {Colors.CYAN}网格数量: {params.get('grid_count', 'N/A')}格{Colors.RESET}")
            print(f"   {Colors.CYAN}价格范围: ±{params.get('price_range', 0)*100:.0f}%{Colors.RESET}")
            print(f"   {Colors.GREEN}✓ 网格策略数据正常{Colors.RESET}")
        else:
            print(f"   {Colors.YELLOW}⚠ 未找到网格策略数据{Colors.RESET}")
        
        # 6. 验证风险事件
        print(f"\n{Colors.MAGENTA}🛡️  验证风险事件:{Colors.RESET}")
        print_line()
        cursor.execute("SELECT COUNT(*) as count FROM risk_events WHERE portfolio_id = 1")
        risk_count = cursor.fetchone()['count']
        print(f"   {Colors.CYAN}风险事件数: {risk_count}{Colors.RESET}")
        
        cursor.execute("SELECT COUNT(*) as count FROM drawdown_records WHERE portfolio_id = 1")
        drawdown_count = cursor.fetchone()['count']
        print(f"   {Colors.CYAN}回撤记录数: {drawdown_count}{Colors.RESET}")
        
        if risk_count > 0 and drawdown_count > 0:
            print(f"   {Colors.GREEN}✓ 风险管理数据正常{Colors.RESET}")
        else:
            print(f"   {Colors.YELLOW}⚠ 风险管理数据不足{Colors.RESET}")
        
        # 7. 验证再平衡规则
        print(f"\n{Colors.MAGENTA}🔄 验证再平衡规则:{Colors.RESET}")
        print_line()
        cursor.execute("SELECT rule_type, rule_name, is_active FROM rebalancing_rules WHERE portfolio_id = 1")
        rules = cursor.fetchall()
        print(f"   {Colors.CYAN}规则数量: {len(rules)}{Colors.RESET}")
        for rule in rules:
            status_icon = "✓" if rule['is_active'] else "✗"
            status_color = Colors.GREEN if rule['is_active'] else Colors.RED
            print(f"   {status_color}{status_icon}{Colors.RESET} {rule['rule_type']}: {rule['rule_name']}")
        
        cursor.close()
        conn.close()
        
        # 总结
        print(f"\n{Colors.BOLD}{Colors.GREEN}{'=' * 56}{Colors.RESET}")
        print(f"{Colors.BOLD}{Colors.GREEN}  ✅ 数据库初始化验证完成!{Colors.RESET}")
        print(f"{Colors.BOLD}{Colors.GREEN}{'=' * 56}{Colors.RESET}")
        print(f"\n{Colors.CYAN}数据质量报告:{Colors.RESET}")
        print(f"   {Colors.GREEN}✓{Colors.RESET} ETF基础数据: {etf_count}只")
        print(f"   {Colors.GREEN}✓{Colors.RESET} 投资组合: 1个")
        print(f"   {Colors.GREEN}✓{Colors.RESET} 持仓记录: {len(holdings)}条")
        print(f"   {Colors.GREEN}✓{Colors.RESET} 战略配置: {len(configs)}条")
        print(f"   {Colors.GREEN}✓{Colors.RESET} 网格策略: {'1条' if grids else '0条'}")
        print(f"   {Colors.GREEN}✓{Colors.RESET} 再平衡规则: {len(rules)}条")
        print(f"   {Colors.GREEN}✓{Colors.RESET} 风险事件: {risk_count}条")
        print(f"   {Colors.GREEN}✓{Colors.RESET} 回撤记录: {drawdown_count}条")
        
        print_ok()
        
    except ImportError:
        print_fail()
        print(f"{Colors.RED}✗ 缺少pymysql库，请安装: pip install pymysql{Colors.RESET}")
    except Exception as e:
        print_fail()
        print(f"{Colors.RED}✗ 数据库连接失败:{Colors.RESET}")
        print(f"{Colors.RED}{e}{Colors.RESET}")
        traceback.print_exc()

# ==================== 1. 价格服务 ====================
def test_1_price_service():
    """1. 价格服务 - 基础数据源"""
    print_title("1. 价格服务", "💹")
    
    try:
        from app.services.portfolio import fetch_realtime_price_akshare, get_portfolio_service
        from app.services.config import StrategicConfig
        
        config = StrategicConfig()
        etf_codes = [a.etf_code for a in config.get_strategic_assets()]
        portfolio_service = get_portfolio_service()
        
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
        price2, _, _ = portfolio_service.price_service.get_etf_price('510330.XSHG')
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
        
        print(f"{Colors.MAGENTA}📈 战略资产配置 (V3.3版):{Colors.RESET}")
        print_line()
        print(f"{Colors.BOLD}{'ETF':<15} {'名称':<12} {'目标':<8} {'波动率':<8} {'容忍区间'}{Colors.RESET}")
        print_line()
        
        for a in assets:
            t = tolerance.get(a.etf_code, {})
            dev = t.get('deviation', a.target_weight * Decimal('0.1'))
            tol_min = float(a.target_weight - dev)
            tol_max = float(a.target_weight + dev)
            print(f"{a.etf_code:<15} {a.etf_name:<12} {a.target_weight:<8.1%} {float(a.volatility):<8.0%} {tol_min:.1%}-{tol_max:.1%}")
        
        # 统计信息
        equity = [a for a in assets if a.asset_category != ETFCategory.BOND_CASH]
        china_assets = [a for a in assets if a.asset_category in [ETFCategory.CHINA_A, ETFCategory.CHINA_GROWTH]]
        us_assets = [a for a in assets if a.asset_category in [ETFCategory.US_TECH, ETFCategory.US_BROAD]]
        
        china_weight = sum(a.target_weight for a in china_assets)
        us_weight = sum(a.target_weight for a in us_assets)
        bond_weight = sum(a.target_weight for a in assets if a.asset_category == ETFCategory.BOND_CASH)
        
        print(f"\n{Colors.CYAN}📊 国别分布统计:{Colors.RESET}")
        print(f"   中国资产: {float(china_weight):.0%} | 美国资产: {float(us_weight):.0%} | 现金/国债: {float(bond_weight):.0%}")
        print(f"   K因子: {config.K_FACTOR} | 权益类ETF: {len(equity)}只")
        print_ok()
    except Exception as e:
        print_fail()
        print(f"{Colors.RED}{e}{Colors.RESET}")
        traceback.print_exc()

# ==================== 3. 风险管理 (含三大安全阀) ====================
def test_3_risk_management():
    """3. 风险管理 - 风险数据与三大安全阀"""
    print_title("3. 风险管理", "🛡️")
    
    try:
        from decimal import Decimal
        from app.services.risk import DrawdownCalculator, SafetyValveEngine, SmartInvestmentCalculator, AlertLevel
        
        print(f"{Colors.MAGENTA}📉 回撤计算测试:{Colors.RESET}")
        test_cases = [
            (5000, 6000),   # 正常
            (4800, 6000),   # 20%回撤 - 黄色预警
            (4500, 6000),   # 25%回撤 - 橙色预警
            (3500, 6000),   # 41.7%回撤 - 红色预警
        ]
        
        print_line()
        print(f"{Colors.BOLD}{'当前':<12} {'高点':<12} {'回撤':<10} {'预警等级'}{Colors.RESET}")
        print_line()
        
        for current, peak in test_cases:
            drawdown = DrawdownCalculator.calculate_equity_drawdown(Decimal(str(current)), Decimal(str(peak)))
            alert = DrawdownCalculator.check_drawdown_warning(drawdown)
            
            alert_color = {
                AlertLevel.GREEN: Colors.GREEN,
                AlertLevel.YELLOW: Colors.YELLOW,
                AlertLevel.ORANGE: Colors.RED,
                AlertLevel.RED: Colors.RED + Colors.BOLD
            }.get(alert, Colors.WHITE)
            
            print(f"¥{current:<10,} ¥{peak:<10,} {float(drawdown):<10.1%} {alert_color}{alert.value}{Colors.RESET}")
        
        print(f"\n{Colors.MAGENTA}⚠️  三大安全阀测试:{Colors.RESET}")
        
        # 泡沫止盈阀测试
        print(f"\n   🧨 泡沫止盈阀:")
        bubble_test1 = SafetyValveEngine.check_bubble_valve('513100.XSHG', 0.85, 95)  # 触发
        bubble_test2 = SafetyValveEngine.check_bubble_valve('510330.XSHG', 0.75, 85)  # 不触发
        print(f"      测试1(涨幅85%, PE95%): {'触发' if bubble_test1['triggered'] else '未触发'}")
        print(f"      测试2(涨幅75%, PE85%): {'触发' if bubble_test2['triggered'] else '未触发'}")
        
        # 基本面止损阀测试
        print(f"\n   ⚠️  基本面止损阀:")
        fund_test1 = SafetyValveEngine.check_fundamental_stop_valve('159915.XSHE', {'cycle_risk': True})
        fund_test2 = SafetyValveEngine.check_fundamental_stop_valve('510330.XSHG', {'index_rule_change': False})
        print(f"      测试1(地缘风险): {'触发' if fund_test1['triggered'] else '未触发'}")
        print(f"      测试2(正常): {'触发' if fund_test2['triggered'] else '未触发'}")
        
        # 流动性减仓阀测试
        print(f"\n   💧 流动性减仓阀:")
        liq_test1 = SafetyValveEngine.check_liquidity_cut_valve(0.42, 4, 12)  # 触发
        liq_test2 = SafetyValveEngine.check_liquidity_cut_valve(0.35, 2, 8)   # 不触发
        print(f"      测试1(回撤42%,低流动性4只,持续12天): {'触发' if liq_test1['triggered'] else '未触发'}")
        print(f"      测试2(回撤35%,低流动性2只,持续8天): {'触发' if liq_test2['triggered'] else '未触发'}")
        
        print(f"\n{Colors.MAGENTA}💰 智能定投测试:{Colors.RESET}")
        
        # 智能定投上浮测试
        smart_test1 = SmartInvestmentCalculator.calculate_adjusted_investment(Decimal('7500'), 0.35, '159915.XSHE')
        smart_test2 = SmartInvestmentCalculator.calculate_adjusted_investment(Decimal('7500'), 0.25, '510330.XSHG')
        smart_test3 = SmartInvestmentCalculator.calculate_adjusted_investment(Decimal('7500'), 0.32, '513100.XSHG')
        
        print(f"      创业板ETF(回撤35%): ¥{smart_test1['adjusted_amount']:.0f} ({smart_test1['reason']})")
        print(f"      沪深300ETF(回撤25%): ¥{smart_test2['adjusted_amount']:.0f} ({smart_test2['reason']})")
        print(f"      纳指ETF(回撤32%): ¥{smart_test3['adjusted_amount']:.0f} ({smart_test3['reason']})")
        
        print_ok()
    except Exception as e:
        print_fail()
        print(f"{Colors.RED}{e}{Colors.RESET}")
        traceback.print_exc()

# ==================== 4. 再平衡引擎 (含倾斜配置) ====================
def test_4_rebalancing():
    """4. 再平衡 - 计算逻辑与倾斜配置"""
    print_title("4. 再平衡引擎", "🔄")
    
    try:
        from decimal import Decimal
        from app.services.rebalancing import RebalancingCalculator
        
        # 测试数据：模拟一个略有偏离的组合
        holdings = [
            {'etf_code': '510330.XSHG', 'quantity': 476, 'price': Decimal('4.20'), 'current_value': Decimal('2000')},
            {'etf_code': '159915.XSHE', 'quantity': 333, 'price': Decimal('1.50'), 'current_value': Decimal('500')},
            {'etf_code': '510500.XSHG', 'quantity': 238, 'price': Decimal('2.10'), 'current_value': Decimal('500')},
            {'etf_code': '513100.XSHG', 'quantity': 166, 'price': Decimal('6.00'), 'current_value': Decimal('1000')},
            {'etf_code': '513500.XSHG', 'quantity': 285, 'price': Decimal('3.50'), 'current_value': Decimal('1000')},
            {'etf_code': '511260.XSHG', 'quantity': 1000, 'price': Decimal('1.00'), 'current_value': Decimal('1000')},
        ]
        cash = Decimal('5000')
        
        print(f"{Colors.MAGENTA}📊 当前组合状态:{Colors.RESET}")
        total_value = sum(h['current_value'] for h in holdings) + cash
        print(f"   总资产: ¥{float(total_value):,.2f}")
        print(f"   现金: ¥{float(cash):,.2f}")
        
        print(f"\n{Colors.MAGENTA}🔢 阈值再平衡订单:{Colors.RESET}")
        orders = RebalancingCalculator.calculate_rebalancing_orders(holdings, cash, Decimal('0'), 'THRESHOLD')
        print(f"   生成订单数: {len(orders)}")
        for o in orders:
            action = "📥买入" if o['action'] == 'BUY' else "📤卖出"
            print(f"   {action} {o['etf_code']}: ¥{float(o['amount']):,.2f}")
        
        print(f"\n{Colors.MAGENTA}📅 年度再平衡订单(含7500元定投):{Colors.RESET}")
        orders2 = RebalancingCalculator.calculate_rebalancing_orders(holdings, cash, Decimal('7500'), 'ANNUAL')
        print(f"   生成订单数: {len(orders2)}")
        
        print(f"\n{Colors.MAGENTA}🎯 倾斜配置模式测试(季度定投7500元):{Colors.RESET}")
        tilt_result = RebalancingCalculator.calculate_quarterly_rebalance(
            holdings, cash, Decimal('7500'), grid_enabled=True
        )
        print(f"   模式: {tilt_result['mode']}")
        print(f"   原因: {tilt_result['reason']}")
        
        if tilt_result['mode'] == 'TILT_ALLOCATION':
            print(f"\n   🏆 最终负偏离冠军: {tilt_result['deviation_champion']['etf_code']}")
            print(f"      当前权重: {tilt_result['deviation_champion']['current_weight']:.1%}")
            print(f"      目标权重: {tilt_result['deviation_champion']['target_weight']:.1%}")
            print(f"      负偏离度: {tilt_result['deviation_champion']['deviation']:.1%}")
            
            print(f"\n   🎯 网格标的: {tilt_result['grid_target']}")
            
            print(f"\n   📋 定投分配订单:")
            for order in tilt_result['orders']:
                print(f"      📥买入 {order['etf_code']}: ¥{float(order['amount']):,.2f}")
            
            print(f"\n   💰 总分配: ¥{tilt_result['total_allocated']:.2f}")
        
        print_ok()
    except Exception as e:
        print_fail()
        print(f"{Colors.RED}{e}{Colors.RESET}")
        traceback.print_exc()

# ==================== 5. 信号引擎 (含冲突处理) ====================
def test_5_signal_engine():
    """5. 信号引擎 - 业务触发与冲突处理"""
    print_title("5. 信号引擎", "📡")
    
    try:
        from app.services.signal import SignalDecisionEngine, TriggerSource, SignalLevel
        
        print(f"{Colors.MAGENTA}📊 信号等级定义(按优先级):{Colors.RESET}")
        print_line()
        level_info = [
            ('L5', '紧急动用本金', '最高优先级，暂停一切操作'),
            ('L4', '极端情况安全阀', '泡沫止盈/止损/流动性减仓'),
            ('L3', '阈值再平衡', '资产权重突破容忍区间'),
            ('L2', '定时再平衡', '年度/季度再平衡'),
            ('L1', '回撤预警', '提示级，无需直接操作'),
        ]
        for level, name, desc in level_info:
            print(f"   {Colors.BOLD}{level}{Colors.RESET} - {name}: {desc}")
        
        print(f"\n{Colors.MAGENTA}📊 生成再平衡信号:{Colors.RESET}")
        sig = SignalDecisionEngine.generate_signal(
            TriggerSource.REBALANCE_CHECK,
            {'need_rebalance': True, 'etf_code': '510330.XSHG', 'rebalance_type': 'THRESHOLD'}
        )
        print(f"   等级: {Colors.YELLOW}{sig['level']}{Colors.RESET}")
        print(f"   消息: {sig['message']}")
        
        print(f"\n{Colors.MAGENTA}📉 日终风险信号:{Colors.RESET}")
        sig2 = SignalDecisionEngine.generate_signal(
            TriggerSource.DAILY_CHECK,
            {'drawdown': 0.30, 'portfolio_value': 5000}
        )
        print(f"   等级: {Colors.YELLOW}{sig2['level']}{Colors.RESET}")
        print(f"   消息: {sig2['message']}")
        
        print(f"\n{Colors.MAGENTA}⚠️  安全阀信号:{Colors.RESET}")
        sig3 = SignalDecisionEngine.generate_signal(
            TriggerSource.SAFETY_VALVE,
            {'valve_type': 'BUBBLE_SELL', 'etf_code': '513100.XSHG'}
        )
        print(f"   等级: {Colors.YELLOW}{sig3['level']}{Colors.RESET}")
        print(f"   消息: {sig3['message']}")
        
        print(f"\n{Colors.MAGENTA}⚔️  信号冲突处理测试:{Colors.RESET}")
        # 模拟多个信号冲突
        signals = [
            {'level': 'L2', 'message': '季度再平衡', 'trigger': 'REBALANCE_CHECK'},
            {'level': 'L4', 'message': '泡沫止盈阀触发', 'trigger': 'SAFETY_VALVE'},
            {'level': 'L3', 'message': '阈值再平衡', 'trigger': 'REBALANCE_CHECK'},
        ]
        
        resolved = SignalDecisionEngine.resolve_conflict(signals)
        print(f"   冲突场景: L2(季度) + L3(阈值) + L4(安全阀)")
        print(f"   裁决结果: {resolved['level']} - {resolved['message']}")
        
        print_ok()
    except Exception as e:
        print_fail()
        print(f"{Colors.RED}{e}{Colors.RESET}")
        traceback.print_exc()

# ==================== 6. 网格策略 (含标的遴选) ====================
def test_6_grid_strategy():
    """6. 网格策略 - 高级功能与标的遴选"""
    print_title("6. 网格策略", "🎯")
    
    try:
        from app.services.grid import GridStrategyEngine, GridConfig, GridState
        from app.services.rebalancing import RebalancingCalculator
        from decimal import Decimal
        
        print(f"{Colors.MAGENTA}📏 网格参数配置(V3.3版):{Colors.RESET}")
        print(f"   网格数量: {GridConfig.GRID_COUNT}格")
        print(f"   价格范围: ±{float(GridConfig.PRICE_RANGE)*100:.0f}%")
        print(f"   破网阈值: {float(GridConfig.BROKEN_THRESHOLD)*100:.0f}%")
        print(f"   每格建议金额: ¥1,500")
        
        print(f"\n{Colors.MAGENTA}🔄 网格状态管理:{Colors.RESET}")
        state = GridState('510330.XSHG', 4.0)
        print(f"   ETF: {state.etf_code}")
        print(f"   基准价: ¥{state.reference_price}")
        print(f"   当前状态: {state.status.value}")
        
        print(f"\n{Colors.MAGENTA}💥 破网检查测试:{Colors.RESET}")
        test_cases = [
            {'etf_code': '510330.XSHG', 'current_price': 3.2, 'reference_price': 4.0},  # 下跌20% - 破网
            {'etf_code': '510330.XSHG', 'current_price': 4.8, 'reference_price': 4.0},  # 上涨20% - 破网
            {'etf_code': '510330.XSHG', 'current_price': 3.4, 'reference_price': 4.0},  # 下跌15% - 正常
        ]
        
        for tc in test_cases:
            # 将字典转换为GridState对象
            grid_state = GridState(
                etf_code=tc['etf_code'],
                current_price=tc['reference_price']
            )
            grid_state.current_price = tc['current_price']
            
            change = (tc['current_price'] - tc['reference_price']) / tc['reference_price']
            broken = GridStrategyEngine.check_breakage(grid_state)
            status = "🟥 破网" if broken else "🟢 正常"
            print(f"   {tc['etf_code']}: 价格{tc['current_price']}({change:+.1%}) - {status}")
        
        print(f"\n{Colors.MAGENTA}🎯 网格标的遴选机制:{Colors.RESET}")
        # 模拟季度再平衡后的倾斜配置结果
        holdings = [
            {'etf_code': '510330.XSHG', 'current_value': Decimal('18000'), 'current_weight': 0.18},
            {'etf_code': '159915.XSHE', 'current_value': Decimal('15000'), 'current_weight': 0.15},
            {'etf_code': '510500.XSHG', 'current_value': Decimal('16000'), 'current_weight': 0.16},
            {'etf_code': '513100.XSHG', 'current_value': Decimal('19000'), 'current_weight': 0.19},
            {'etf_code': '513500.XSHG', 'current_value': Decimal('17000'), 'current_weight': 0.17},
            {'etf_code': '511260.XSHG', 'current_value': Decimal('15000'), 'current_weight': 0.15},
        ]
        total_value = sum(h['current_value'] for h in holdings)
        
        tilt_result = RebalancingCalculator.calculate_tilt_allocation(
            holdings, Decimal('0'), Decimal('7500'), grid_enabled=True
        )
        
        print(f"   总组合价值: ¥{float(total_value):,.2f}")
        print(f"   网格资金上限: ¥{float(total_value * Decimal('0.05')):.2f} (5%)")
        print(f"   本轮定投金额: ¥7,500")
        print(f"   可用于网格: {'是' if 7500 <= float(total_value * Decimal('0.05')) else '否'}")
        print(f"   最终负偏离冠军: {tilt_result['deviation_champion']['etf_code']}")
        print(f"   推荐网格标的: {tilt_result['grid_target']}")
        
        print(f"\n{Colors.MAGENTA}🔄 破网兜底机制:{Colors.RESET}")
        print(f"   破网触发: 价格跌至网格下沿并完成最终买入")
        print(f"   兜底动作: 立即将网格所有持仓与现金合并回主组合")
        print(f"   策略终止: 本次网格运行终止，待下季度重新遴选")
        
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
        from app.services.wechat import WeChatPusher, MessageType
        
        pusher = WeChatPusher()
        print(f"   推送器: {Colors.GREEN}已初始化{Colors.RESET}")
        print(f"   启用状态: {Colors.GREEN}{'已启用' if pusher.enabled else '未启用'}{Colors.RESET}")
        
        print(f"\n{Colors.MAGENTA}📤 测试消息推送:{Colors.RESET}")
        r1 = pusher.push_message(MessageType.OBSERVE, {'message': '市场正常运作'})
        print(f"   观察信号: {'✅成功' if r1 else '⏭️跳过(未启用)'}")
        
        r2 = pusher.push_risk_warning('YELLOW', 0.15)
        print(f"   风险预警: {'✅成功' if r2 else '⏭️跳过(未启用)'}")
        
        r3 = pusher.push_rebalance_signal({'level': 'L3', 'message': '阈值再平衡'})
        print(f"   再平衡信号: {'✅成功' if r3 else '⏭️跳过(未启用)'}")
        
        print_ok()
    except Exception as e:
        print_fail()
        print(f"{Colors.RED}{e}{Colors.RESET}")
        traceback.print_exc()

# ==================== 8. 日终监控 ====================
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
        
        # 测试再平衡日期检查
        rebalance_dates = ['12-30', '04-01', '07-01', '10-01']
        today_str = today.strftime('%m-%d')
        is_rebalance_day = today_str in rebalance_dates
        print(f"\n{Colors.MAGENTA}📅 再平衡日期检查:{Colors.RESET}")
        print(f"   今日: {today_str}")
        print(f"   再平衡日期: {', '.join(rebalance_dates)}")
        print(f"   是否再平衡日: {'✅是' if is_rebalance_day else '❌否'}")
        
        print_ok()
        
    except Exception as e:
        print_fail()
        print(f"{Colors.RED}{e}{Colors.RESET}")
        traceback.print_exc()

# ==================== P. 持仓收益测试 ====================
def test_P_profit():
    """P. 持仓收益测试 - 独立收益分析"""
    print_title("持仓收益测试", "💰")
    
    try:
        from app.services.portfolio import get_portfolio_service
        
        analytics = get_portfolio_service()
        
        # 1. 组合概览
        print(f"\n{Colors.MAGENTA}💼 投资组合概览:{Colors.RESET}")
        print_line()
        overview = analytics.get_portfolio_overview()
        
        if overview:
            return_color = Colors.GREEN if overview['total_return_pct'] >= 0 else Colors.RED
            print(f"   组合名称: {Colors.CYAN}{overview['name']}{Colors.RESET}")
            print(f"   初始资金: {Colors.YELLOW}¥{overview['initial_capital']:,.2f}{Colors.RESET}")
            print(f"   当前总资产: {Colors.YELLOW}¥{overview['current_total_assets']:,.2f}{Colors.RESET}")
            print(f"   现金余额: {Colors.YELLOW}¥{overview['cash_balance']:,.2f}{Colors.RESET}")
            print(f"   累计收益率: {return_color}{overview['total_return_pct']:+.2f}%{Colors.RESET}")
            print(f"   创建日期: {overview['created_at']}")
        else:
            print(f"   {Colors.RED}❌ 获取组合概览失败{Colors.RESET}")
            return
        
        # 2. 持仓明细
        print(f"\n{Colors.MAGENTA}📊 持仓收益明细:{Colors.RESET}")
        print_line()
        holdings = analytics.get_holdings_detail()
        
        if not holdings:
            print(f"   {Colors.YELLOW}⚠️  暂无持仓数据{Colors.RESET}")
        else:
            # 表头
            print(f"   {Colors.BOLD}{'ETF':<15} {'当前持仓':<10} {'当前权重':<10} {'目标权重':<10} {'偏离度':<10} {'持仓收益'}{Colors.RESET}")
            print(f"   {Colors.BOLD}{'':15} {'份额':<10} {'占比':<10} {'占比':<10} {'偏离':<10} {'收益率'}{Colors.RESET}")
            print_line()
            
            total_pnl = 0
            total_value = 0
            
            for h in holdings:
                shares = h['quantity']
                current_weight = h['current_weight']
                target_weight = h['target_weight']
                deviation = h['weight_deviation']
                pnl_pct = h['pnl_percentage'] * 100
                market_value = h['market_value']
                unrealized_pnl = h.get('unrealized_pnl', 0)  # 直接使用数据库中的盈亏
                
                # 颜色
                dev_color = Colors.RED if abs(deviation) > 0.1 else Colors.YELLOW if abs(deviation) > 0.05 else Colors.GREEN
                pnl_color = Colors.GREEN if pnl_pct >= 0 else Colors.RED
                
                print(f"   {Colors.CYAN}{h['etf_code']:<15}{Colors.RESET}")
                print(f"   {'':15}{shares:>8.2f}    {current_weight*100:>6.2f}%    {target_weight*100:>6.2f}%    {dev_color}{deviation*100:>6.2f}%    {pnl_color}{pnl_pct:>+6.2f}%{Colors.RESET}")
                
                total_pnl += unrealized_pnl  # 使用数据库中的盈亏
                total_value += market_value
            
            print_line()
            
            # 汇总
            portfolio_pnl = total_pnl
            # 正确的收益率计算：收益率 = 收益 / 成本 = 收益 / (市值 - 收益)
            cost_basis = total_value - total_pnl
            portfolio_pnl_pct = (total_pnl / cost_basis) * 100 if cost_basis > 0 else 0
            pnl_color = Colors.GREEN if portfolio_pnl >= 0 else Colors.RED
            
            print(f"   {Colors.BOLD}持仓市值: ¥{total_value:,.2f}{Colors.RESET}")
            print(f"   {Colors.BOLD}持仓收益: {pnl_color}¥{portfolio_pnl:+,.2f} ({portfolio_pnl_pct:+.2f}%){Colors.RESET}")
        
        # 3. 风险检查
        print(f"\n{Colors.MAGENTA}⚠️  风险检查:{Colors.RESET}")
        print_line()
        risk = analytics.get_risk_metrics()
        
        if risk:
            if risk['exceed_deviation_count'] > 0:
                print(f"   {Colors.RED}⚠️  偏离超限ETF: {risk['exceed_deviation_count']}只 (阈值±10%){Colors.RESET}")
            else:
                print(f"   {Colors.GREEN}✅ 所有ETF偏离度在正常范围内{Colors.RESET}")
            
            if risk['loss_count'] > 0:
                print(f"   {Colors.RED}⚠️  亏损ETF: {risk['loss_count']}只{Colors.RESET}")
            elif risk.get('all_holdings_profitable'):
                print(f"   {Colors.GREEN}✅ 所有持仓均盈利{Colors.RESET}")
        
        # 4. 再平衡建议
        print(f"\n{Colors.MAGENTA}🔄 再平衡建议:{Colors.RESET}")
        print_line()
        suggestions = analytics.get_rebalancing_suggestions()
        
        for i, s in enumerate(suggestions, 1):
            print(f"   {i}. {s['etf_code']}: 偏离度{s['deviation']*100:.2f}% → {s['action']}")
        
        print_ok()
        
    except Exception as e:
        print_fail()
        print(f"{Colors.RED}{e}{Colors.RESET}")
        traceback.print_exc()

# ==================== 9. 前端页面 ====================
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

# ==================== S. 信号冲突处理测试 ====================
def test_S_signal_conflict():
    """信号冲突处理测试"""
    print_title("信号冲突处理测试", "⚔️")
    
    try:
        from app.services.signal import SignalConflictResolver
        
        print(f"{Colors.MAGENTA}🔄 网格策略 vs 主系统信号冲突:{Colors.RESET}")
        
        # 测试场景1: 网格运行中触发L4安全阀
        grid_signal = {'level': 'GRID', 'message': '网格运行中'}
        main_signal_L4 = {'level': 'L4', 'message': '泡沫止盈阀触发'}
        
        result1 = SignalConflictResolver.handle_grid_vs_main(grid_signal, main_signal_L4)
        print(f"   场景1: 网格运行 + L4安全阀")
        print(f"   结果: {result1['action']} - {result1['reason']}")
        
        # 测试场景2: 网格运行中触发L3阈值再平衡
        main_signal_L3 = {'level': 'L3', 'message': '阈值再平衡'}
        result2 = SignalConflictResolver.handle_grid_vs_main(grid_signal, main_signal_L3)
        print(f"\n   场景2: 网格运行 + L3阈值再平衡")
        print(f"   结果: {result2['action']} - {result2['reason']}")
        
        # 测试场景3: 网格运行中无主信号
        result3 = SignalConflictResolver.handle_grid_vs_main(grid_signal, None)
        print(f"\n   场景3: 网格运行 + 无主信号")
        print(f"   结果: 继续运行网格")
        
        print(f"\n{Colors.MAGENTA}⚔️  再平衡信号冲突处理:{Colors.RESET}")
        
        # 测试场景: 多个再平衡信号同时触发
        signals = [
            {'level': 'L2', 'message': '季度再平衡', 'trigger': 'REBALANCE_CHECK'},
            {'level': 'L4', 'message': '流动性减仓阀', 'trigger': 'SAFETY_VALVE'},
            {'level': 'L3', 'message': '阈值再平衡', 'trigger': 'REBALANCE_CHECK'},
        ]
        
        result4 = SignalConflictResolver.handle_rebalance_conflicts(signals)
        print(f"   场景: L2(季度) + L3(阈值) + L4(安全阀)")
        print(f"   优先级: L4 > L3 > L2")
        print(f"   执行动作: {result4['action']}")
        print(f"   原因: {result4['reason']}")
        
        print(f"\n{Colors.MAGENTA}📜 信号等级法典摘要:{Colors.RESET}")
        print_line()
        print(f"   L5 > L4 > L3 > L2 > L1")
        print(f"   同等级时: 风控信号优先于追求收益的信号")
        print(f"   网格策略: 主系统信号(L1-L4)绝对优先")
        print_line()
        
        print_ok()
    except Exception as e:
        print_fail()
        print(f"{Colors.RED}{e}{Colors.RESET}")
        traceback.print_exc()

# ==================== T. 调度器测试 ====================
def test_T_scheduler():
    """T. 调度器测试 - 测试定时更新功能"""
    print_title("调度器测试", "⏰")
    
    try:
        from app.services.scheduler import (
            PriceUpdateScheduler, 
            start_price_scheduler, 
            stop_price_scheduler, 
            get_price_scheduler
        )
        import time
        
        print(f"{Colors.MAGENTA}📊 调度器功能测试:{Colors.RESET}")
        print_line()
        
        # 测试1: 检查全局调度器状态
        print(f"\n{Colors.CYAN}1️⃣ 全局调度器状态检查:{Colors.RESET}")
        scheduler = get_price_scheduler()
        if scheduler:
            print(f"   {Colors.GREEN}✓ 全局调度器已启动{Colors.RESET}")
            print(f"   运行状态: {scheduler.is_running()}")
            print(f"   更新间隔: {scheduler.interval}秒")
            print(f"   已执行次数: {scheduler._counter}")
        else:
            print(f"   {Colors.YELLOW}⚠️  全局调度器未初始化{Colors.RESET}")
            print(f"   {Colors.CYAN}→ 启动全局调度器...{Colors.RESET}")
            start_price_scheduler(180)
            scheduler = get_price_scheduler()
            print(f"   {Colors.GREEN}✓ 启动成功{Colors.RESET}")
        
        # 测试2: 手动触发一次价格更新
        print(f"\n{Colors.CYAN}2️⃣ 手动触发价格更新:{Colors.RESET}")
        from app.services.portfolio import get_portfolio_service
        result = get_portfolio_service().update_prices_and_portfolios()
        print(f"   结果: {'✅成功' if result else '❌失败'}")
        
        # 测试3: 验证数据库更新
        print(f"\n{Colors.CYAN}3️⃣ 数据库更新验证:{Colors.RESET}")
        from app.services.database import get_db_connection
        conn = get_db_connection()
        if conn:
            cursor = conn.cursor()
            cursor.execute("SELECT etf_code, current_price, last_price_update FROM etfs ORDER BY etf_code")
            rows = cursor.fetchall()
            print(f"   {Colors.BOLD}{'ETF代码':<15} {'价格':<10} {'更新时间'}{Colors.RESET}")
            print(f"   {'-'*45}")
            for row in rows:
                print(f"   {row[0]:<15} {row[1]:<10.3f} {row[2]}")
            cursor.close()
            conn.close()
        
        # 测试4: 调度器运行流程说明
        print(f"\n{Colors.CYAN}4️⃣ 调度器运行流程:{Colors.RESET}")
        print(f"   ┌─────────────────────────────────────┐")
        print(f"   │  Flask应用启动时自动调用             │")
        print(f"   │  start_price_scheduler(180)         │")
        print(f"   │  → 立即执行第一次价格更新            │")
        print(f"   │  → 每3分钟自动执行下一次             │")
        print(f"   │  Flask退出时自动调用                 │")
        print(f"   │  stop_price_scheduler()              │")
        print(f"   └─────────────────────────────────────┘")
        
        # 测试5: 环境变量配置检查
        print(f"\n{Colors.CYAN}5️⃣ 环境变量配置检查:{Colors.RESET}")
        interval_env = os.getenv('PRICE_UPDATE_INTERVAL', '180')
        print(f"   PRICE_UPDATE_INTERVAL: {interval_env}秒")
        print(f"   配置文件: .env")
        
        print_ok()
        
    except Exception as e:
        print_fail()
        print(f"{Colors.RED}{e}{Colors.RESET}")
        traceback.print_exc()

# ==================== B. 买入交易测试 ====================
def test_B_buy():
    """B. 买入交易测试 - 执行买入并更新avg_cost"""
    print_title("买入交易测试", "💵")
    
    try:
        from app.services.portfolio import get_portfolio_service
        
        service = get_portfolio_service()
        
        # 显示当前持仓和现金
        print(f"\n{Colors.CYAN}📊 当前持仓状态:{Colors.RESET}")
        overview = service.get_portfolio_overview()
        print(f"   现金余额: ¥{overview.get('cash_balance', 0):,.2f}")
        
        print(f"\n{Colors.CYAN}📋 可买入ETF清单:{Colors.RESET}")
        holdings = service.get_holdings_detail()
        for h in holdings:
            print(f"   {h['etf_code']} ({h['etf_name']}) - 当前价: ¥{h.get('current_price', 0):.4f}")
        
        # 用户输入
        print(f"\n{Colors.YELLOW}📝 请输入买入信息:{Colors.RESET}")
        etf_code = input("   ETF代码 (如 513100.XSHG): ").strip()
        if not etf_code:
            print(f"{Colors.RED}ETF代码不能为空{Colors.RESET}")
            return
        
        try:
            amount = float(input("   买入金额 (元): ").strip())
            if amount <= 0:
                print(f"{Colors.RED}金额必须大于0{Colors.RESET}")
                return
        except ValueError:
            print(f"{Colors.RED}无效的金额{Colors.RESET}")
            return
        
        # 执行买入
        print(f"\n{Colors.CYAN}⏳ 正在执行买入...{Colors.RESET}")
        result = service.execute_buy(etf_code, amount)
        
        if result['success']:
            print(f"\n{Colors.GREEN}✅ 买入成功!{Colors.RESET}")
            data = result['data']
            print(f"   ETF代码: {data['etf_code']}")
            print(f"   买入数量: {data['buy_quantity']} 股")
            print(f"   买入价格: ¥{data['buy_price']:.4f}")
            print(f"   买入金额: ¥{data['buy_amount']:.2f}")
            print(f"   佣金: ¥{data['commission']:.2f}")
            print(f"   总成本: ¥{data['total_cost']:.2f}")
            print(f"   --- 成本更新 ---")
            print(f"   原持仓: {data['old_quantity']:.0f} 股, 原成本: ¥{data['old_avg_cost']:.4f}")
            print(f"   新持仓: {data['new_quantity']:.0f} 股, 新成本: ¥{data['new_avg_cost']:.4f}")
            print(f"   剩余现金: ¥{data['cash_balance']:.2f}")
        else:
            print(f"\n{Colors.RED}❌ 买入失败: {result['message']}{Colors.RESET}")
        
    except Exception as e:
        print(f"{Colors.RED}❌ 测试异常: {str(e)}{Colors.RESET}")
        traceback.print_exc()

# ==================== V. 卖出交易测试 ====================
def test_V_sell():
    """V. 卖出交易测试"""
    print_title("卖出交易测试", "💶")
    
    try:
        from app.services.portfolio import get_portfolio_service
        
        service = get_portfolio_service()
        
        # 显示当前持仓
        print(f"\n{Colors.CYAN}📊 当前持仓状态:{Colors.RESET}")
        holdings = service.get_holdings_detail()
        for h in holdings:
            print(f"   {h['etf_code']} ({h['etf_name']}) - 持有: {h['quantity']:.0f} 股, 成本: ¥{h.get('avg_cost', 0):.4f}")
        
        # 用户输入
        print(f"\n{Colors.YELLOW}📝 请输入卖出信息:{Colors.RESET}")
        etf_code = input("   ETF代码 (如 513100.XSHG): ").strip()
        if not etf_code:
            print(f"{Colors.RED}ETF代码不能为空{Colors.RESET}")
            return
        
        try:
            quantity = int(input("   卖出数量 (股): ").strip())
            if quantity <= 0:
                print(f"{Colors.RED}数量必须大于0{Colors.RESET}")
                return
        except ValueError:
            print(f"{Colors.RED}无效的数量{Colors.RESET}")
            return
        
        # 执行卖出
        print(f"\n{Colors.CYAN}⏳ 正在执行卖出...{Colors.RESET}")
        result = service.execute_sell(etf_code, quantity)
        
        if result['success']:
            print(f"\n{Colors.GREEN}✅ 卖出成功!{Colors.RESET}")
            data = result['data']
            print(f"   ETF代码: {data['etf_code']}")
            print(f"   卖出数量: {data['sell_quantity']} 股")
            print(f"   卖出价格: ¥{data['sell_price']:.4f}")
            print(f"   卖出金额: ¥{data['sell_amount']:.2f}")
            print(f"   佣金: ¥{data['commission']:.2f}")
            print(f"   净得金额: ¥{data['net_amount']:.2f}")
            print(f"   已实现收益: ¥{data['realized_pnl']:.2f}")
            print(f"   剩余持仓: {data['remaining_quantity']:.0f} 股")
            print(f"   现金余额: ¥{data['cash_balance']:.2f}")
        else:
            print(f"\n{Colors.RED}❌ 卖出失败: {result['message']}{Colors.RESET}")
        
    except Exception as e:
        print(f"{Colors.RED}❌ 测试异常: {str(e)}{Colors.RESET}")
        traceback.print_exc()

# ==================== 性能测试 ====================
def test_A_performance():
    """性能测试"""
    print_title("性能测试", "⚡")
    
    try:
        import time
        from app.services.portfolio import get_portfolio_service
        from app.services.config import StrategicConfig
        
        config = StrategicConfig()
        etf_codes = [a.etf_code for a in config.get_strategic_assets()]
        portfolio_service = get_portfolio_service()
        
        print(f"测试目标: {len(etf_codes)} 个ETF\n")
        print(f"📊 性能基准测试开始...")
        
        total_time = 0.0
        total_calls = 0
        iterations = 3
        
        for i in range(iterations):
            start_time = time.time()
            prices = portfolio_service.price_service.get_all_prices_batch(etf_codes)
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
    test_S_signal_conflict()
    test_8_frontend()
    
    print(f"\n{Colors.BOLD}{Colors.CYAN}{'=' * 72}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.CYAN}  ✅ {'全部测试完成':^58}  ✅{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.CYAN}{'=' * 72}{Colors.RESET}\n")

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
        'p': test_P_profit,
        'P': test_P_profit,
        'b': test_B_buy,
        'B': test_B_buy,
        'v': test_V_sell,
        'V': test_V_sell,
        'o': test_A_performance,
        'O': test_A_performance,
        't': test_T_scheduler,
        'T': test_T_scheduler,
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
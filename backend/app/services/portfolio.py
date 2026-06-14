"""
组合管理服务 - 统一服务层

功能说明：
- PortfolioService：统一服务（价格更新 + 组合计算 + 分析查询）

数据流：
  1. update_prices_and_portfolios() → 更新 etfs + portfolios 表
  2. 所有查询基于上述数据，避免重复计算

使用方法：
    service = PortfolioService()
    
    # 定时更新（完整数据流）
    service.update_prices_and_portfolios()
    
    # 查询
    service.get_portfolio_overview()
    service.get_holdings_detail()
    service.get_risk_metrics()
    service.get_rebalancing_suggestions()
"""

import logging
import random
import threading
import warnings
from typing import Optional, Tuple, Dict, List
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, as_completed
import pandas as pd

logger = logging.getLogger(__name__)

# 屏蔽akshare的pandas版本警告
warnings.filterwarnings('ignore', message='为了支持更多特性，请将 Pandas 升级到 .*')

# AKShare可用性检查
try:
    import akshare as ak
    AKSHARE_AVAILABLE = True
except ImportError:
    AKSHARE_AVAILABLE = False


class PriceService:
    """
    ETF价格服务
    
    功能：
    - 从AKShare获取实时ETF价格
    - 本地缓存（30秒有效期）
    - 全局ETF数据缓存（60秒有效期）
    - 批量并发获取多个ETF价格
    """

    CACHE_DURATION = 30
    ETF_CACHE_DURATION = 60

    def __init__(self):
        self.etf_mapping = {
            '159915.XSHE': 'sz159915',
            '159920.XSHE': 'sz159920',
            '510500.XSHG': 'sh510500',
            '511260.XSHG': 'sh511260',
            '513100.XSHG': 'sh513100',
            '510330.XSHG': 'sh510330',
            '513500.XSHG': 'sh513500',
        }
        self._price_cache: Dict[str, Tuple[float, float, float, datetime]] = {}

    def get_cached_price(self, symbol: str) -> Optional[Tuple[float, float, float]]:
        """从本地缓存获取价格"""
        if symbol in self._price_cache:
            price, change, percent, timestamp = self._price_cache[symbol]
            if (datetime.now() - timestamp).total_seconds() < self.CACHE_DURATION:
                return price, change, percent
        return None

    def set_cached_price(self, symbol: str, price: float, change: float, percent: float):
        """设置本地价格缓存"""
        self._price_cache[symbol] = (price, change, percent, datetime.now())

    def get_etf_price(self, symbol: str) -> Tuple[float, float, float]:
        """获取ETF价格（带缓存）"""
        cached = self.get_cached_price(symbol)
        if cached:
            return cached

        if symbol not in self.etf_mapping:
            return self._get_mock_price(symbol)

        ak_code = self.etf_mapping[symbol]
        price, change, percent = _get_all_etf_prices_cached(ak_code)

        if price is not None:
            self.set_cached_price(symbol, price, change, percent)
            return price, change, percent

        return self._get_mock_price(symbol)

    def get_all_prices_batch(self, symbols: List[str]) -> Dict[str, Tuple[float, float, float]]:
        """批量获取多个ETF价格（并发）"""
        def fetch_one(symbol):
            return symbol, self.get_etf_price(symbol)

        with ThreadPoolExecutor(max_workers=4) as executor:
            futures = {executor.submit(fetch_one, s): s for s in symbols}
            results = {}
            for f in as_completed(futures):
                symbol, price = f.result()
                results[symbol] = price
            return results

    def _get_mock_price(self, symbol: str) -> Tuple[float, float, float]:
        """生成模拟价格（包含涨跌额和涨跌幅）"""
        base_prices = {
            '159915.XSHE': 3.946,
            '159920.XSHE': 1.2,
            '510500.XSHG': 8.658,
            '511260.XSHG': 135.475,
            '513100.XSHG': 2.146,
            '510330.XSHG': 5.064,
            '513500.XSHG': 2.485,
        }
        base = base_prices.get(symbol, 10.0)
        # 生成-2%到+2%之间的随机涨跌幅
        percent_change = random.uniform(-2, 2)
        price = round(base * (1 + percent_change / 100), 3)
        change = round(price - base, 3)
        return price, change, percent_change


# 全局ETF数据缓存
_global_etf_cache = {'data': None, 'timestamp': None}
_cache_lock = threading.Lock()


def _fetch_all_etf_data() -> Optional[pd.DataFrame]:
    """从AKShare获取所有ETF数据"""
    try:
        if not AKSHARE_AVAILABLE:
            return None
        import akshare as ak  # noqa: F401
        return ak.fund_etf_category_sina(symbol='ETF基金')
    except Exception as e:
        logger.error(f"获取ETF数据失败: {e}")
        return None


def _get_all_etf_prices_cached(ak_code: str) -> Tuple[Optional[float], Optional[float], Optional[float]]:
    """从全局缓存获取单个ETF价格（线程安全）"""
    global _global_etf_cache

    current_time = datetime.now()
    if (_global_etf_cache['data'] is not None and
        _global_etf_cache['timestamp'] is not None and
            (current_time - _global_etf_cache['timestamp']).total_seconds() < PriceService.ETF_CACHE_DURATION):
        etf_data = _global_etf_cache['data']
    else:
        with _cache_lock:
            if (_global_etf_cache['data'] is not None and
                _global_etf_cache['timestamp'] is not None and
                    (datetime.now() - _global_etf_cache['timestamp']).total_seconds() < PriceService.ETF_CACHE_DURATION):
                etf_data = _global_etf_cache['data']
            else:
                logger.info("缓存过期，重新获取ETF数据...")
                etf_data = _fetch_all_etf_data()
                if etf_data is not None:
                    _global_etf_cache['data'] = etf_data
                    _global_etf_cache['timestamp'] = datetime.now()

    if etf_data is not None and not etf_data.empty:
        try:
            result = etf_data[etf_data['代码'] == ak_code]
            if not result.empty:
                price = result['最新价'].iloc[0] if pd.notna(result['最新价'].iloc[0]) else None
                change = result['涨跌额'].iloc[0] if pd.notna(result['涨跌额'].iloc[0]) else 0.0
                percent = result['涨跌幅'].iloc[0] if pd.notna(result['涨跌幅'].iloc[0]) else 0.0
                if price is not None:
                    return float(price), float(change), float(percent)
        except Exception as e:
            logger.debug(f"解析ETF数据失败: {e}")

    return None, None, None


# 全局实例
_price_service = PriceService()


class PortfolioService:
    """
    组合统一服务
    
    功能：
    1. 价格更新（etfs表）
    2. 组合市值计算（portfolios表）
    3. 查询分析
    
    数据流：
    update_prices_and_portfolios()
      ├──> UPDATE etfs (current_price, price_change, etc.)
      └──> UPDATE portfolios (current_total_assets, last_calculated)
    """

    def __init__(self):
        self.price_service = _price_service

    def update_prices_and_portfolios(self) -> bool:
        """
        统一更新入口：价格 + 组合市值 + 持仓市值
        确保数据流完整，只计算一次
        """
        from .database import get_db_connection

        try:
            connection = get_db_connection()
            if not connection:
                return False

            cursor = connection.cursor()

            # ========== 1. 更新 ETF 价格 ==========
            cursor.execute("SELECT etf_code FROM etfs")
            etf_codes = [row[0] for row in cursor.fetchall()]

            updated_etfs = 0
            for etf_code in etf_codes:
                price, change, percent = self.price_service.get_etf_price(etf_code)
                current_time = datetime.now()
                cursor.execute("""
                    UPDATE etfs 
                    SET current_price = %s, price_change = %s, change_percent = %s, last_price_update = %s
                    WHERE etf_code = %s
                """, (price, change, percent, current_time, etf_code))
                if cursor.rowcount > 0:
                    updated_etfs += 1

            # ========== 2. 更新持仓市值和盈亏 ==========
            cursor.execute("""
                UPDATE holdings h
                JOIN etfs e ON h.etf_id = e.id
                SET h.market_value = h.quantity * e.current_price,
                    h.market_price = e.current_price,
                    h.unrealized_pnl = (h.quantity * e.current_price) - h.total_cost,
                    h.pnl_percentage = CASE WHEN h.total_cost > 0 THEN 
                        ((h.quantity * e.current_price) - h.total_cost) / h.total_cost 
                        ELSE 0 END,
                    h.updated_at = NOW()
                WHERE h.portfolio_id = (SELECT id FROM portfolios WHERE status = 'ACTIVE' LIMIT 1)
            """)

            # ========== 3. 更新持仓权重和偏离度 ==========
            # 获取所有活跃组合ID
            cursor.execute("SELECT id FROM portfolios WHERE status = 'ACTIVE'")
            portfolio_ids = [row[0] for row in cursor.fetchall()]

            for portfolio_id in portfolio_ids:
                # 获取总资产（持仓市值 + 现金）
                cursor.execute("""
                    SELECT COALESCE(SUM(h.market_value), 0) + COALESCE(p.cash_balance, 0) 
                    FROM holdings h
                    JOIN portfolios p ON h.portfolio_id = p.id
                    WHERE h.portfolio_id = %s AND p.status = 'ACTIVE'
                """, (portfolio_id,))
                total_assets = cursor.fetchone()[0]

                # 更新每只ETF的当前权重和偏离度（以总资产为分母）
                if total_assets > 0:
                    cursor.execute("""
                        UPDATE holdings h
                        SET h.current_weight = h.market_value / %s,
                            h.weight_deviation = ABS(h.current_weight - h.target_weight)
                        WHERE h.portfolio_id = %s
                    """, (total_assets, portfolio_id))

            # ========== 4. 更新组合市值 ==========

            for portfolio_id in portfolio_ids:
                self._calculate_and_update_portfolio_value(cursor, portfolio_id)

            connection.commit()
            cursor.close()
            connection.close()

            logger.info(f"更新完成: {updated_etfs}/{len(etf_codes)} ETFs, {len(portfolio_ids)} 组合")
            return True

        except Exception as e:
            logger.error(f"统一更新失败: {str(e)}")
            return False

    def _calculate_and_update_portfolio_value(self, cursor, portfolio_id: int):
        """
        计算并更新单个组合市值
        总资产 = 持仓市值 + 现金余额
        """
        # 计算持仓总市值
        cursor.execute("""
            SELECT COALESCE(SUM(h.market_value), 0)
            FROM holdings h
            WHERE h.portfolio_id = %s
        """, (portfolio_id,))
        holdings_value = cursor.fetchone()[0]

        # 获取现金余额
        cursor.execute("""
            SELECT cash_balance FROM portfolios WHERE id = %s
        """, (portfolio_id,))
        cash_balance = cursor.fetchone()[0] or 0

        # 总资产 = 持仓市值 + 现金
        total_assets = holdings_value + cash_balance

        # 更新组合总资产
        cursor.execute("""
            UPDATE portfolios 
            SET current_total_assets = %s, last_calculated = NOW()
            WHERE id = %s
        """, (total_assets, portfolio_id))

    # ========== 查询分析方法 ==========

    def get_portfolio_overview(self, portfolio_id: int = 1) -> Optional[Dict]:
        """获取投资组合概览"""
        from .database import get_db_connection
        
        try:
            connection = get_db_connection()
            if not connection:
                return None
            
            cursor = connection.cursor(dictionary=True)
            cursor.execute("""
                SELECT name, initial_capital, current_total_assets, cash_balance, created_at
                FROM portfolios WHERE id = %s
            """, (portfolio_id,))
            portfolio = cursor.fetchone()
            
            if not portfolio:
                cursor.close()
                connection.close()
                return None
            
            initial = float(portfolio['initial_capital'])
            current = float(portfolio['current_total_assets'])
            total_return_pct = (current - initial) / initial * 100
            
            result = {
                'name': portfolio['name'],
                'initial_capital': initial,
                'current_total_assets': current,
                'cash_balance': float(portfolio['cash_balance']),
                'total_return_pct': total_return_pct,
                'created_at': portfolio['created_at']
            }
            
            cursor.close()
            connection.close()
            return result
            
        except Exception as e:
            logger.error(f"获取组合概览失败: {str(e)}")
            return None

    def get_holdings_detail(self, portfolio_id: int = 1) -> List[Dict]:
        """获取持仓明细"""
        from .database import get_db_connection
        
        try:
            connection = get_db_connection()
            if not connection:
                return []
            
            cursor = connection.cursor(dictionary=True)
            cursor.execute("""
                SELECT h.*, e.etf_code, e.etf_name, e.current_price
                FROM holdings h
                JOIN etfs e ON h.etf_id = e.id
                WHERE h.portfolio_id = %s
                ORDER BY h.pnl_percentage DESC
            """, (portfolio_id,))
            holdings = cursor.fetchall()
            
            result = []
            for h in holdings:
                result.append({
                    'etf_code': h['etf_code'],
                    'etf_name': h['etf_name'],
                    'quantity': float(h['quantity']),
                    'avg_cost': float(h['avg_cost']),
                    'current_price': float(h['current_price']) if h['current_price'] else 0,
                    'market_value': float(h['market_value']),
                    'unrealized_pnl': float(h['unrealized_pnl']),
                    'current_weight': float(h['current_weight']),
                    'target_weight': float(h['target_weight']),
                    'weight_deviation': float(h['weight_deviation']),
                    'pnl_percentage': float(h['pnl_percentage'])
                })
            
            cursor.close()
            connection.close()
            return result
            
        except Exception as e:
            logger.error(f"获取持仓明细失败: {str(e)}")
            return []

    def get_risk_metrics(self, portfolio_id: int = 1) -> Dict:
        """计算风险指标"""
        from .database import get_db_connection
        
        try:
            connection = get_db_connection()
            if not connection:
                return {}
            
            cursor = connection.cursor(dictionary=True)
            
            cursor.execute("""
                SELECT COUNT(*) as cnt
                FROM holdings
                WHERE portfolio_id = %s AND ABS(weight_deviation) > 0.1
            """, (portfolio_id,))
            exceed_count = cursor.fetchone()['cnt']
            
            cursor.execute("""
                SELECT COUNT(*) as cnt
                FROM holdings
                WHERE portfolio_id = %s AND pnl_percentage < 0
            """, (portfolio_id,))
            loss_count = cursor.fetchone()['cnt']
            
            cursor.close()
            connection.close()
            
            return {
                'exceed_deviation_count': exceed_count,
                'loss_count': loss_count,
                'all_holdings_profitable': loss_count == 0
            }
            
        except Exception as e:
            logger.error(f"计算风险指标失败: {str(e)}")
            return {}

    def execute_buy(self, etf_code: str, amount: float, price: Optional[float] = None) -> Dict:
        """
        执行买入交易，自动计算新的平均成本
        
        参数:
            etf_code: ETF代码 (如 '513100.XSHG')
            amount: 买入金额（元）
            price: 买入价格（如果不指定则使用当前市价）
            
        返回:
            执行结果字典
        """
        from .database import get_db_connection
        
        try:
            connection = get_db_connection()
            if not connection:
                return {'success': False, 'message': '数据库连接失败'}
            
            cursor = connection.cursor(dictionary=True)
            
            # 1. 获取ETF信息
            cursor.execute("SELECT id FROM etfs WHERE etf_code = %s", (etf_code,))
            etf_result = cursor.fetchone()
            if not etf_result:
                cursor.close()
                connection.close()
                return {'success': False, 'message': f'ETF不存在: {etf_code}'}
            etf_id = etf_result['id']
            
            # 2. 获取当前持仓信息
            cursor.execute("""
                SELECT quantity, avg_cost, total_cost, market_value
                FROM holdings
                WHERE etf_id = %s AND portfolio_id = (SELECT id FROM portfolios WHERE status = 'ACTIVE' LIMIT 1)
            """, (etf_id,))
            holding = cursor.fetchone()
            
            # 3. 确定买入价格
            if price is None:
                cursor.execute("SELECT current_price FROM etfs WHERE etf_code = %s", (etf_code,))
                price_result = cursor.fetchone()
                if not price_result or not price_result['current_price']:
                    cursor.close()
                    connection.close()
                    return {'success': False, 'message': f'无法获取价格: {etf_code}'}
                price = float(price_result['current_price'])
            
            if price <= 0:
                cursor.close()
                connection.close()
                return {'success': False, 'message': '价格必须大于0'}
            
            # 4. 计算买入数量（按金额买入，取整到最小交易单位）
            buy_quantity = amount / price
            cursor.execute("SELECT min_trade_unit FROM etfs WHERE id = %s", (etf_id,))
            min_unit = cursor.fetchone()['min_trade_unit'] or 100
            # 按最小交易单位取整
            buy_quantity = int(buy_quantity / min_unit) * min_unit
            
            if buy_quantity <= 0:
                cursor.close()
                connection.close()
                return {'success': False, 'message': f'金额{amount}不足以买入最小单位{min_unit}股'}
            
            actual_amount = buy_quantity * price
            commission = actual_amount * 0.0003  # 假设佣金万三
            
            # 5. 检查现金是否足够
            cursor.execute("""
                SELECT id, cash_balance FROM portfolios WHERE status = 'ACTIVE' LIMIT 1
            """)
            portfolio = cursor.fetchone()
            if not portfolio:
                cursor.close()
                connection.close()
                return {'success': False, 'message': '未找到活跃组合'}
            
            total_cost_amount = actual_amount + commission
            if float(portfolio['cash_balance']) < total_cost_amount:
                cursor.close()
                connection.close()
                return {'success': False, 'message': f'现金不足，需要{total_cost_amount:.2f}元，现有{portfolio["cash_balance"]:.2f}元'}
            
            # 6. 计算新的平均成本
            if holding:
                old_quantity = float(holding['quantity'])
                old_avg_cost = float(holding['avg_cost'])
                old_total_cost = float(holding['total_cost'])
                new_quantity = old_quantity + buy_quantity
                new_total_cost = old_total_cost + actual_amount + commission
                new_avg_cost = new_total_cost / new_quantity
            else:
                # 新建持仓
                old_quantity = 0
                old_avg_cost = 0
                old_total_cost = 0
                new_quantity = buy_quantity
                new_total_cost = actual_amount + commission
                new_avg_cost = price  # 新仓成本即买入价
            
            # 7. 获取组合ID
            portfolio_id = portfolio['id']
            
            # 8. 计算新的市值和盈亏
            new_market_value = new_quantity * price
            new_unrealized_pnl = new_market_value - new_total_cost
            new_pnl_percentage = new_unrealized_pnl / new_total_cost if new_total_cost > 0 else 0
            
            # 9. 更新持仓表
            if holding:
                cursor.execute("""
                    UPDATE holdings SET
                        quantity = %s,
                        available_quantity = %s,
                        avg_cost = %s,
                        total_cost = %s,
                        market_value = %s,
                        market_price = %s,
                        unrealized_pnl = %s,
                        pnl_percentage = %s,
                        updated_at = NOW()
                    WHERE etf_id = %s AND portfolio_id = %s
                """, (new_quantity, new_quantity, new_avg_cost, new_total_cost, 
                     new_market_value, price, new_unrealized_pnl, new_pnl_percentage,
                     etf_id, portfolio_id))
            else:
                cursor.execute("""
                    INSERT INTO holdings 
                    (portfolio_id, etf_id, quantity, available_quantity, avg_cost, total_cost, 
                     market_value, market_price, unrealized_pnl, pnl_percentage, target_weight)
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s,
                        (SELECT COALESCE(target_weight, 0) FROM strategic_configs WHERE etf_id = %s AND portfolio_id = %s LIMIT 1)
                    )
                """, (portfolio_id, etf_id, new_quantity, new_quantity, new_avg_cost, new_total_cost,
                     new_market_value, price, new_unrealized_pnl, new_pnl_percentage, etf_id, portfolio_id))
            
            # 9. 更新现金余额
            new_cash_balance = float(portfolio['cash_balance']) - total_cost_amount
            cursor.execute("""
                UPDATE portfolios SET cash_balance = %s WHERE id = %s
            """, (new_cash_balance, portfolio_id))
            
            # 10. 记录交易（可选）
            cursor.execute("""
                INSERT INTO trades 
                (portfolio_id, etf_id, trade_type, quantity, price, amount, commission, status, created_at)
                VALUES (%s, %s, 'BUY', %s, %s, %s, %s, 'COMPLETED', NOW())
            """, (portfolio_id, etf_id, buy_quantity, price, actual_amount, commission))
            
            connection.commit()
            
            result = {
                'success': True,
                'message': f'买入成功',
                'data': {
                    'etf_code': etf_code,
                    'buy_quantity': buy_quantity,
                    'buy_price': price,
                    'buy_amount': actual_amount,
                    'commission': commission,
                    'total_cost': total_cost_amount,
                    'old_quantity': old_quantity,
                    'new_quantity': new_quantity,
                    'old_avg_cost': old_avg_cost,
                    'new_avg_cost': new_avg_cost,
                    'cash_balance': new_cash_balance
                }
            }
            
            cursor.close()
            connection.close()
            
            logger.info(f"买入成功: {etf_code} x {buy_quantity} @ {price}, 金额: {actual_amount}")
            return result
            
        except Exception as e:
            logger.error(f"买入执行失败: {str(e)}")
            if 'connection' in locals():
                connection.rollback()
                cursor.close()
                connection.close()
            return {'success': False, 'message': f'买入失败: {str(e)}'}

    def execute_sell(self, etf_code: str, quantity: int, price: Optional[float] = None) -> Dict:
        """
        执行卖出交易
        
        参数:
            etf_code: ETF代码
            quantity: 卖出数量
            price: 卖出价格（如果不指定则使用当前市价）
            
        返回:
            执行结果字典
        """
        from .database import get_db_connection
        
        try:
            connection = get_db_connection()
            if not connection:
                return {'success': False, 'message': '数据库连接失败'}
            
            cursor = connection.cursor(dictionary=True)
            
            # 1. 获取ETF信息
            cursor.execute("SELECT id FROM etfs WHERE etf_code = %s", (etf_code,))
            etf_result = cursor.fetchone()
            if not etf_result:
                cursor.close()
                connection.close()
                return {'success': False, 'message': f'ETF不存在: {etf_code}'}
            etf_id = etf_result['id']
            
            # 2. 获取当前持仓
            cursor.execute("""
                SELECT h.id, h.quantity, h.avg_cost, h.total_cost, h.available_quantity,
                       p.id as portfolio_id, p.cash_balance
                FROM holdings h
                JOIN portfolios p ON h.portfolio_id = p.id
                WHERE h.etf_id = %s AND p.status = 'ACTIVE'
            """, (etf_id,))
            holding = cursor.fetchone()
            
            if not holding:
                cursor.close()
                connection.close()
                return {'success': False, 'message': f'无持仓: {etf_code}'}
            
            if int(holding['quantity']) < quantity:
                cursor.close()
                connection.close()
                return {'success': False, 'message': f'持仓不足，当前持有{holding["quantity"]}股'}
            
            # 3. 确定卖出价格
            if price is None:
                cursor.execute("SELECT current_price FROM etfs WHERE etf_code = %s", (etf_code,))
                price_result = cursor.fetchone()
                if not price_result or not price_result['current_price']:
                    cursor.close()
                    connection.close()
                    return {'success': False, 'message': f'无法获取价格: {etf_code}'}
                price = float(price_result['current_price'])
            
            # 4. 计算收益
            sell_amount = quantity * price
            commission = sell_amount * 0.0003
            net_amount = sell_amount - commission
            
            # 成本计算（按比例减少）
            cost_ratio = quantity / float(holding['quantity'])
            reduce_cost = float(holding['total_cost']) * cost_ratio
            realized_pnl = net_amount - reduce_cost
            
            # 5. 更新持仓（卖出后）
            new_quantity = int(holding['quantity']) - quantity
            new_total_cost = float(holding['total_cost']) - reduce_cost
            new_avg_cost = new_total_cost / new_quantity if new_quantity > 0 else 0
            new_market_value = new_quantity * price
            new_unrealized_pnl = new_market_value - new_total_cost if new_quantity > 0 else 0
            new_pnl_percentage = new_unrealized_pnl / new_total_cost if new_total_cost > 0 else 0
            
            cursor.execute("""
                UPDATE holdings SET
                    quantity = %s,
                    available_quantity = %s,
                    total_cost = %s,
                    avg_cost = %s,
                    market_value = %s,
                    market_price = %s,
                    unrealized_pnl = %s,
                    pnl_percentage = %s,
                    updated_at = NOW()
                WHERE id = %s
            """, (new_quantity, new_quantity, new_total_cost, new_avg_cost,
                  new_market_value, price, new_unrealized_pnl, new_pnl_percentage, holding['id']))
            
            # 6. 更新现金
            new_cash = float(holding['cash_balance']) + net_amount
            cursor.execute("""
                UPDATE portfolios SET cash_balance = %s WHERE id = %s
            """, (new_cash, holding['portfolio_id']))
            
            # 7. 记录交易
            cursor.execute("""
                INSERT INTO trades 
                (portfolio_id, etf_id, trade_type, quantity, price, amount, commission, status, created_at)
                VALUES (%s, %s, 'SELL', %s, %s, %s, %s, 'COMPLETED', NOW())
            """, (holding['portfolio_id'], etf_id, quantity, price, sell_amount, commission))
            
            connection.commit()
            
            result = {
                'success': True,
                'message': f'卖出成功',
                'data': {
                    'etf_code': etf_code,
                    'sell_quantity': quantity,
                    'sell_price': price,
                    'sell_amount': sell_amount,
                    'commission': commission,
                    'net_amount': net_amount,
                    'realized_pnl': realized_pnl,
                    'remaining_quantity': new_quantity,
                    'cash_balance': new_cash
                }
            }
            
            cursor.close()
            connection.close()
            
            logger.info(f"卖出成功: {etf_code} x {quantity} @ {price}, 收益: {realized_pnl:.2f}")
            return result
            
        except Exception as e:
            logger.error(f"卖出执行失败: {str(e)}")
            if 'connection' in locals():
                connection.rollback()
                cursor.close()
                connection.close()
            return {'success': False, 'message': f'卖出失败: {str(e)}'}

    def get_rebalancing_suggestions(self, portfolio_id: int = 1, top_n: int = 3) -> List[Dict]:
        """获取再平衡建议（偏离度 TOP N）"""
        from .database import get_db_connection
        
        try:
            connection = get_db_connection()
            if not connection:
                return []
            
            cursor = connection.cursor(dictionary=True)
            cursor.execute("""
                SELECT e.etf_code, h.weight_deviation as dev
                FROM holdings h
                JOIN etfs e ON h.etf_id = e.id
                WHERE h.portfolio_id = %s
                ORDER BY ABS(h.weight_deviation) DESC
                LIMIT %s
            """, (portfolio_id, top_n))
            top_deviations = cursor.fetchall()
            
            result = []
            for row in top_deviations:
                dev = float(row['dev'])
                result.append({
                    'etf_code': row['etf_code'],
                    'deviation': abs(dev),
                    'action': '加仓' if dev < 0 else '减仓'
                })
            
            cursor.close()
            connection.close()
            return result
            
        except Exception as e:
            logger.error(f"获取再平衡建议失败: {str(e)}")
            return []


# 全局实例
_portfolio_service: Optional[PortfolioService] = None


def get_portfolio_service() -> PortfolioService:
    """获取组合服务实例（单例）"""
    global _portfolio_service
    if _portfolio_service is None:
        _portfolio_service = PortfolioService()
    return _portfolio_service


def fetch_realtime_price_akshare(etf_code: str) -> Tuple[float, float, float]:
    """获取ETF实时价格"""
    try:
        return _price_service.get_etf_price(etf_code)
    except Exception as e:
        logger.error(f"价格获取失败 {etf_code}: {e}")
        return 0.0, 0.0, 0.0

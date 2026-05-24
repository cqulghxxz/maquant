"""
组合管理服务 - 价格获取 + 组合计算

功能说明：
- PriceService：ETF实时价格获取（带缓存）
- PortfolioCalculator：投资组合指标计算

数据来源：
- 实时价格：AKShare接口获取
- 历史价格：数据库缓存

使用方法：
    # 获取单个价格
    price, change, percent = fetch_realtime_price_akshare('510330.XSHG')

    # 批量获取价格
    prices = price_service.get_all_prices_batch(['510330.XSHG', '159915.XSHE'])

    # 更新价格到数据库
    update_realtime_prices()

    # 计算组合指标
    calculator = PortfolioCalculator()
    calculator.calculate_portfolio_metrics(portfolio_id=1)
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

    Attributes:
        CACHE_DURATION: 本地价格缓存有效期（秒）
        ETF_CACHE_DURATION: 全局ETF数据缓存有效期（秒）

    Usage:
        price_service = PriceService()
        price, change, percent = price_service.get_etf_price('510330.XSHG')
        prices = price_service.get_all_prices_batch(['510330.XSHG', '159915.XSHE'])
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
        """
        从本地缓存获取价格

        Args:
            symbol: ETF代码

        Returns:
            (价格, 涨跌额, 涨跌幅) 或 None
        """
        if symbol in self._price_cache:
            price, change, percent, timestamp = self._price_cache[symbol]
            if (datetime.now() - timestamp).total_seconds() < self.CACHE_DURATION:
                return price, change, percent
        return None

    def set_cached_price(self, symbol: str, price: float, change: float, percent: float):
        """
        设置本地价格缓存

        Args:
            symbol: ETF代码
            price: 当前价格
            change: 涨跌额
            percent: 涨跌幅
        """
        """设置价格缓存"""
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
_cache_lock = threading.Lock()  # 缓存更新锁


def _fetch_all_etf_data() -> Optional[pd.DataFrame]:
    """从AKShare获取所有ETF数据"""
    try:
        return ak.fund_etf_category_sina(symbol='ETF基金')
    except Exception as e:
        logger.error(f"获取ETF数据失败: {e}")
        return None


def _get_all_etf_prices_cached(ak_code: str) -> Tuple[Optional[float], Optional[float], Optional[float]]:
    """从全局缓存获取单个ETF价格（线程安全）"""
    global _global_etf_cache

    # 第一次检查缓存（不加锁，快速路径）
    current_time = datetime.now()
    if (_global_etf_cache['data'] is not None and
        _global_etf_cache['timestamp'] is not None and
            (current_time - _global_etf_cache['timestamp']).total_seconds() < PriceService.ETF_CACHE_DURATION):
        etf_data = _global_etf_cache['data']
    else:
        # 缓存不存在或已过期，需要更新
        with _cache_lock:
            # 双重检查：获取锁后再次检查缓存（其他线程可能已更新）
            if (_global_etf_cache['data'] is not None and
                _global_etf_cache['timestamp'] is not None and
                    (datetime.now() - _global_etf_cache['timestamp']).total_seconds() < PriceService.ETF_CACHE_DURATION):
                etf_data = _global_etf_cache['data']
            else:
                # 缓存确实过期，重新获取
                logger.info("缓存过期，重新获取ETF数据...")
                etf_data = _fetch_all_etf_data()
                if etf_data is not None:
                    _global_etf_cache['data'] = etf_data
                    _global_etf_cache['timestamp'] = datetime.now()

    # 查找目标ETF
    if etf_data is not None and not etf_data.empty:
        try:
            result = etf_data[etf_data['代码'] == ak_code]
            if not result.empty:
                price = result['最新价'].iloc[0] if pd.notna(
                    result['最新价'].iloc[0]) else None
                change = result['涨跌额'].iloc[0] if pd.notna(
                    result['涨跌额'].iloc[0]) else 0.0
                percent = result['涨跌幅'].iloc[0] if pd.notna(
                    result['涨跌幅'].iloc[0]) else 0.0
                if price is not None:
                    return float(price), float(change), float(percent)
        except Exception as e:
            logger.debug(f"解析ETF数据失败: {e}")

    return None, None, None


# 全局实例
price_service = PriceService()


def fetch_realtime_price_akshare(etf_code: str) -> Tuple[float, float, float]:
    """使用价格服务获取ETF实时价格"""
    try:
        return price_service.get_etf_price(etf_code)
    except Exception as e:
        logger.error(f"价格获取失败 {etf_code}: {e}")
        return 0.0, 0.0, 0.0


def update_realtime_prices() -> bool:
    """更新实时价格到数据库"""
    from .database import get_db_connection

    try:
        connection = get_db_connection()
        if not connection:
            return False

        cursor = connection.cursor()
        cursor.execute("SELECT etf_code FROM etfs")
        etf_codes = [row[0] for row in cursor.fetchall()]

        updated_count = 0
        for etf_code in etf_codes:
            price, change, percent = fetch_realtime_price_akshare(etf_code)

            # 使用北京时间（容器已设置 TZ=Asia/Shanghai）
            current_time = datetime.now()
            cursor.execute("""
                UPDATE etfs 
                SET current_price = %s, price_change = %s, change_percent = %s, last_price_update = %s
                WHERE etf_code = %s
            """, (price, change, percent, current_time, etf_code))

            if cursor.rowcount > 0:
                updated_count += 1

        connection.commit()
        cursor.close()
        connection.close()

        logger.info(f"实时价格更新完成: {updated_count}/{len(etf_codes)}")
        return True

    except Exception as e:
        logger.error(f"实时价格更新失败: {str(e)}")
        return False


class PortfolioCalculator:
    """投资组合计算"""

    def calculate_all_portfolio_metrics(self):
        """计算所有投资组合的持仓指标"""
        from .database import get_db_connection

        try:
            connection = get_db_connection()
            if not connection:
                return False

            cursor = connection.cursor()
            cursor.execute(
                "SELECT id FROM portfolios WHERE status = 'ACTIVE'")
            portfolios = [row[0] for row in cursor.fetchall()]

            for portfolio_id in portfolios:
                self.calculate_portfolio_metrics(portfolio_id)

            cursor.close()
            connection.close()
            return True

        except Exception as e:
            logger.error(f"计算组合指标失败: {str(e)}")
            return False

    def calculate_portfolio_metrics(self, portfolio_id: int):
        """计算指定投资组合的持仓指标"""
        from .database import get_db_connection

        try:
            connection = get_db_connection()
            if not connection:
                return

            cursor = connection.cursor()

            # 计算总市值 (关联holdings表和etfs表，通过etf_id)
            cursor.execute("""
                SELECT COALESCE(SUM(h.quantity * e.current_price), 0)
                FROM holdings h
                JOIN etfs e ON h.etf_id = e.id
                WHERE h.portfolio_id = %s
            """, (portfolio_id,))
            total_value = cursor.fetchone()[0]

            # 更新组合市值
            cursor.execute("""
                UPDATE portfolios 
                SET current_total_assets = %s, last_calculated = NOW()
                WHERE id = %s
            """, (float(total_value), portfolio_id))

            cursor.close()
            connection.close()

        except Exception as e:
            logger.error(f"计算组合 {portfolio_id} 指标失败: {str(e)}")


class PortfolioAnalytics:
    """
    投资组合分析服务
    
    功能：
    - 组合概览查询
    - 持仓收益明细
    - 风险指标分析
    - 再平衡建议生成
    """
    
    def get_portfolio_overview(self, portfolio_id: int = 1) -> Optional[Dict]:
        """
        获取投资组合概览
        
        Returns:
            {
                'name': '组合名称',
                'initial_capital': 300000.00,
                'current_total_assets': 164062.10,
                'cash_balance': 17120.00,
                'total_return_pct': -45.31,
                'created_at': datetime
            }
        """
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
        """
        获取持仓明细
        
        Returns:
            [
                {
                    'etf_code': '510330.XSHG',
                    'etf_name': '沪深300ETF',
                    'quantity': 11500.00,
                    'current_weight': 0.1938,
                    'target_weight': 0.2000,
                    'weight_deviation': 0.0062,
                    'pnl_percentage': 0.0382,
                    'market_value': 32424.00
                }
            ]
        """
        from .database import get_db_connection
        
        try:
            connection = get_db_connection()
            if not connection:
                return []
            
            cursor = connection.cursor(dictionary=True)
            cursor.execute("""
                SELECT h.*, e.etf_code, e.etf_name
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
                    'current_weight': float(h['current_weight']),
                    'target_weight': float(h['target_weight']),
                    'weight_deviation': float(h['weight_deviation']),
                    'pnl_percentage': float(h['pnl_percentage']),
                    'market_value': float(h['market_value'])
                })
            
            cursor.close()
            connection.close()
            return result
            
        except Exception as e:
            logger.error(f"获取持仓明细失败: {str(e)}")
            return []
    
    def calculate_risk_metrics(self, portfolio_id: int = 1) -> Dict:
        """
        计算风险指标
        
        Returns:
            {
                'exceed_deviation_count': 2,
                'loss_count': 1,
                'all_holdings_profitable': False
            }
        """
        from .database import get_db_connection
        
        try:
            connection = get_db_connection()
            if not connection:
                return {}
            
            cursor = connection.cursor(dictionary=True)
            
            # 偏离超限数量
            cursor.execute("""
                SELECT COUNT(*) as cnt
                FROM holdings
                WHERE portfolio_id = %s AND ABS(weight_deviation) > 0.1
            """, (portfolio_id,))
            exceed_count = cursor.fetchone()['cnt']
            
            # 亏损数量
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
    
    def get_rebalancing_suggestions(self, portfolio_id: int = 1, top_n: int = 3) -> List[Dict]:
        """
        获取再平衡建议（偏离度 TOP N）
        
        Returns:
            [
                {
                    'etf_code': '159915.XSHE',
                    'deviation': 0.1661,
                    'action': '加仓'  # 或 '减仓'
                }
            ]
        """
        from .database import get_db_connection
        
        try:
            connection = get_db_connection()
            if not connection:
                return []
            
            cursor = connection.cursor(dictionary=True)
            cursor.execute("""
                SELECT e.etf_code, ABS(h.weight_deviation) as dev
                FROM holdings h
                JOIN etfs e ON h.etf_id = e.id
                WHERE h.portfolio_id = %s
                ORDER BY dev DESC
                LIMIT %s
            """, (portfolio_id, top_n))
            top_deviations = cursor.fetchall()
            
            result = []
            for row in top_deviations:
                result.append({
                    'etf_code': row['etf_code'],
                    'deviation': float(row['dev']),
                    'action': '加仓' if float(row['dev']) < 0 else '减仓'
                })
            
            cursor.close()
            connection.close()
            return result
            
        except Exception as e:
            logger.error(f"获取再平衡建议失败: {str(e)}")
            return []


# 全局实例
_portfolio_analytics: Optional[PortfolioAnalytics] = None


def get_portfolio_analytics() -> PortfolioAnalytics:
    """获取组合分析服务实例"""
    global _portfolio_analytics
    if _portfolio_analytics is None:
        _portfolio_analytics = PortfolioAnalytics()
    return _portfolio_analytics

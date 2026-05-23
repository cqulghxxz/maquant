# app/portfolio/price_service.py
import logging
import time
import random
import pandas as pd
from typing import Optional, Tuple, Dict, List
from datetime import datetime, timezone
from concurrent.futures import ThreadPoolExecutor, as_completed
from .calculator import calculate_all_portfolio_metrics

logger = logging.getLogger(__name__)

# AKShare可用性检查
try:
    import akshare as ak
    AKSHARE_AVAILABLE = True
    logger.info("AKShare模块加载成功，将使用真实数据")
except (ImportError, Exception) as e:
    AKSHARE_AVAILABLE = False
    logger.warning(f"AKShare模块不可用: {e}")

class PriceService:
    """价格服务 - 属于组合管理领域"""
    
    # 缓存配置
    CACHE_DURATION = 30  # 缓存有效期（秒）
    
    def __init__(self):
        self.etf_mapping = {
            '159915.XSHE': 'sz159915',  # 易方达创业板ETF
            '159920.XSHE': 'sz159920',  # 华夏恒生ETF
            '510500.XSHG': 'sh510500',  # 南方中证500ETF
            '511260.XSHG': 'sh511260',  # 国泰上证国债ETF
            '513100.XSHG': 'sh513100',  # 国泰纳斯达克100ETF
            '510330.XSHG': 'sh510330',  # 工银沪深300ETF
            '513500.XSHG': 'sh513500',  # 博时标普500ETF
        }
        
        # 价格缓存：{symbol: (price, change, percent, timestamp)}
        self._price_cache: Dict[str, Tuple[float, float, float, datetime]] = {}
        
    def get_cached_price(self, symbol: str) -> Optional[Tuple[float, float, float]]:
        """从缓存获取价格（如果未过期）"""
        if symbol in self._price_cache:
            price, change, percent, timestamp = self._price_cache[symbol]
            if (datetime.now() - timestamp).total_seconds() < self.CACHE_DURATION:
                return price, change, percent
        return None
    
    def set_cached_price(self, symbol: str, price: float, change: float, percent: float):
        """设置价格缓存"""
        self._price_cache[symbol] = (price, change, percent, datetime.now())
        
    def get_etf_price_with_change(self, symbol: str, max_retries: int = 1) -> Tuple[Optional[float], Optional[float], Optional[float]]:
        """获取 ETF 价格和涨跌幅（带缓存）"""
        # 检查缓存
        cached = self.get_cached_price(symbol)
        if cached:
            logger.debug(f"从缓存获取 {symbol}: {cached[0]}")
            return cached
            
        if symbol not in self.etf_mapping:
            logger.warning(f"未知的 ETF 代码: {symbol}")
            mock_price = self._get_mock_price(symbol)
            return mock_price, 0.0, 0.0
            
        ak_code = self.etf_mapping[symbol]
        
        # 减少重试次数，缩短等待时间
        for attempt in range(max_retries):
            try:
                # 优先使用全局ETF数据（一次获取所有）
                price, change, percent = self._get_from_global_cache(ak_code)
                if price is not None:
                    logger.info(f"获取价格成功 {symbol}: {price}")
                    self.set_cached_price(symbol, price, change, percent)
                    return price, change, percent
                    
            except Exception as e:
                logger.debug(f"尝试 {attempt + 1} 失败 {symbol}: {e}")
                
            if attempt < max_retries - 1:
                # 缩短等待时间：0.5-1秒
                wait_time = random.uniform(0.5, 1)
                time.sleep(wait_time)
        
        # 所有尝试都失败，返回模拟价格
        mock_price = self._get_mock_price(symbol)
        logger.info(f"获取价格失败 {symbol}，使用模拟价格: {mock_price}")
        return mock_price, 0.0, 0.0
    
    def _get_from_global_cache(self, ak_code: str) -> Tuple[Optional[float], Optional[float], Optional[float]]:
        """从全局ETF缓存获取价格（一次获取所有）"""
        return _get_all_etf_prices_cached(ak_code)
    
    def get_all_etf_prices_batch(self, symbols: List[str]) -> Dict[str, Tuple[float, float, float]]:
        """批量获取多个ETF价格（并发优化）"""
        results = {}
        
        def fetch_one(symbol: str) -> Tuple[str, Tuple[float, float, float]]:
            price, change, percent = self.get_etf_price_with_change(symbol)
            return symbol, (price or 0.0, change or 0.0, percent or 0.0)
        
        # 使用线程池并发获取
        with ThreadPoolExecutor(max_workers=4) as executor:
            futures = {executor.submit(fetch_one, symbol): symbol for symbol in symbols}
            for future in as_completed(futures):
                try:
                    symbol, price_data = future.result()
                    results[symbol] = price_data
                except Exception as e:
                    symbol = futures[future]
                    logger.error(f"获取 {symbol} 失败: {e}")
                    results[symbol] = (0.0, 0.0, 0.0)
        
        return results
    
    def _get_mock_price(self, symbol: str) -> float:
        """生成模拟价格"""
        base_prices = {
            '159915.XSHE': 2.0,
            '159920.XSHE': 1.2,
            '510500.XSHG': 5.5,
            '511260.XSHG': 101.5,
            '513100.XSHG': 12.8,
            '510330.XSHG': 9.3,
            '513500.XSHG': 5.2,  # 博时标普500ETF
        }
        base_price = base_prices.get(symbol, 10.0)
        return round(base_price * random.uniform(0.99, 1.01), 3)

# 全局实例
price_service = PriceService()

# ========== 全局ETF数据缓存（关键优化） ==========
_global_etf_data_cache = {
    'data': None,
    'timestamp': None
}
_ETF_CACHE_DURATION = 60  # 全局缓存有效期（秒）

def _fetch_all_etf_data_from_akshare() -> Optional[pd.DataFrame]:
    """从AKShare获取所有ETF数据（全局获取一次）"""
    try:
        logger.info("正在从AKShare获取所有ETF数据...")
        etf_data = ak.fund_etf_category_sina(symbol='ETF基金')
        logger.info(f"成功获取ETF数据，共 {len(etf_data)} 条记录")
        return etf_data
    except Exception as e:
        logger.error(f"获取ETF数据失败: {e}")
        return None

def _get_all_etf_prices_cached(ak_code: str) -> Tuple[Optional[float], Optional[float], Optional[float]]:
    """从全局缓存获取单个ETF价格（避免重复请求）"""
    global _global_etf_data_cache
    
    current_time = datetime.now()
    
    # 检查全局缓存是否有效
    if (_global_etf_data_cache['data'] is not None and 
        _global_etf_data_cache['timestamp'] is not None and
        (current_time - _global_etf_data_cache['timestamp']).total_seconds() < _ETF_CACHE_DURATION):
        
        logger.debug(f"使用全局缓存数据（共 {len(_global_etf_data_cache['data'])} 条）")
        etf_data = _global_etf_data_cache['data']
    else:
        # 缓存过期，重新获取
        logger.info("全局缓存已过期，重新获取ETF数据...")
        etf_data = _fetch_all_etf_data_from_akshare()
        if etf_data is not None:
            _global_etf_data_cache['data'] = etf_data
            _global_etf_data_cache['timestamp'] = current_time
    
    # 从数据中查找目标ETF
    if etf_data is not None and not etf_data.empty:
        try:
            result = etf_data[etf_data['代码'] == ak_code]
            if not result.empty:
                price = result['最新价'].iloc[0] if '最新价' in result.columns and pd.notna(result['最新价'].iloc[0]) else None
                change = result['涨跌额'].iloc[0] if '涨跌额' in result.columns and pd.notna(result['涨跌额'].iloc[0]) else 0.0
                percent = result['涨跌幅'].iloc[0] if '涨跌幅' in result.columns and pd.notna(result['涨跌幅'].iloc[0]) else 0.0
                
                if price is not None:
                    return float(price), float(change), float(percent)
        except Exception as e:
            logger.debug(f"解析ETF数据失败: {e}")
    
    return None, None, None

def fetch_realtime_price_akshare(etf_code):
    """
    使用价格服务获取ETF实时价格
    返回: (当前价格, 价格变动, 变动百分比)
    """
    try:
        current_price, price_change, change_percent = price_service.get_etf_price_with_change(etf_code)
        return current_price, price_change, change_percent
        
    except Exception as e:
        logger.error(f"价格获取失败 {etf_code}: {e}")
        return None, None, None

def fetch_realtime_price_simulation(etf_code):
    """
    模拟价格获取 - 作为备用方案
    """
    try:
        base_prices = {
            '159915.XSHE': 2.0,
            '159920.XSHE': 1.2, 
            '510500.XSHG': 5.5,
            '511260.XSHG': 101.5,
            '513100.XSHG': 12.8,
            '510330.XSHG': 9.3,
            '513500.XSHG': 5.2,
        }
        base_price = base_prices.get(etf_code, 10.0)
        # 在基础价格附近随机波动
        current_price = round(base_price * random.uniform(0.99, 1.01), 3)
        price_change = round(current_price - base_price, 3)
        change_percent = round((price_change / base_price) * 100, 2)
        
        logger.info(f"模拟价格获取: {etf_code} -> {current_price}")
        return current_price, price_change, change_percent
        
    except Exception as e:
        logger.error(f"模拟价格获取失败 {etf_code}: {e}")
        return None, None, None

def get_all_etf_codes():
    """获取所有ETF代码"""
    from services.database import get_db_connection
    
    try:
        connection = get_db_connection()
        if not connection:
            return []
        
        cursor = connection.cursor()
        cursor.execute("SELECT etf_code FROM strategic_etfs")
        etf_codes = [row[0] for row in cursor.fetchall()]
        
        cursor.close()
        connection.close()
        return etf_codes
    except Exception as e:
        logger.error(f"获取ETF代码失败: {e}")
        return []

def update_realtime_prices():
    """更新实时价格到数据库"""
    from services.database import get_db_connection
    
    try:
        connection = get_db_connection()
        if not connection:
            return False
            
        cursor = connection.cursor()
        etf_codes = get_all_etf_codes()
        
        updated_count = 0
        akshare_success_count = 0
        
        for etf_code in etf_codes:
            # 首先尝试AKShare获取真实数据
            current_price, price_change, change_percent = fetch_realtime_price_akshare(etf_code)
            
            # 如果AKShare失败，使用备用方案
            if current_price is None:
                current_price, price_change, change_percent = fetch_realtime_price_simulation(etf_code)
                if current_price is None:
                    continue
            else:
                akshare_success_count += 1
            
            # 更新数据库 - 使用带时区的时间
            current_time = datetime.now(timezone.utc)
            cursor.execute("""
                UPDATE strategic_etfs 
                SET current_price = %s, 
                    price_change = %s,
                    change_percent = %s,
                    last_price_update = %s
                WHERE etf_code = %s
            """, (
                current_price,
                price_change,
                change_percent,
                current_time,
                etf_code
            ))
            
            if cursor.rowcount > 0:
                updated_count += 1
        
        connection.commit()
        cursor.close()
        connection.close()

        # 🎯 关键修复：添加这一行！
        calculate_all_portfolio_metrics()
        
        # 记录数据源统计
        data_source = "真实数据" if akshare_success_count > 0 else "模拟数据"
        logger.info(f"实时价格更新完成: {updated_count}/{len(etf_codes)} ({data_source}: {akshare_success_count})")
        return True
        
    except Exception as e:
        logger.error(f"实时价格更新失败: {str(e)}")
        return False

def benchmark_price_fetch(etf_codes: List[str], iterations: int = 3) -> Dict:
    """
    性能基准测试
    
    Args:
        etf_codes: ETF代码列表
        iterations: 测试迭代次数
        
    Returns:
        性能统计结果
    """
    print("\n" + "=" * 60)
    print("        性能基准测试")
    print("=" * 60)
    
    # 测试单次获取（串行）
    print(f"\n1️⃣ 测试串行获取 {len(etf_codes)} 个ETF...")
    serial_times = []
    for i in range(iterations):
        start = time.time()
        for etf_code in etf_codes:
            fetch_realtime_price_akshare(etf_code)
        elapsed = time.time() - start
        serial_times.append(elapsed)
        print(f"   第 {i+1} 次: {elapsed:.2f}秒")
    
    avg_serial = sum(serial_times) / len(serial_times)
    print(f"   平均耗时: {avg_serial:.2f}秒")
    
    # 测试批量获取（并发）
    print(f"\n2️⃣ 测试批量获取（并发）...")
    batch_times = []
    for i in range(iterations):
        start = time.time()
        results = price_service.get_all_etf_prices_batch(etf_codes)
        elapsed = time.time() - start
        batch_times.append(elapsed)
        print(f"   第 {i+1} 次: {elapsed:.2f}秒")
    
    avg_batch = sum(batch_times) / len(batch_times)
    print(f"   平均耗时: {avg_batch:.2f}秒")
    
    # 缓存测试
    print(f"\n3️⃣ 测试缓存命中...")
    cache_times = []
    for i in range(iterations):
        start = time.time()
        for etf_code in etf_codes:
            fetch_realtime_price_akshare(etf_code)  # 应该命中缓存
        elapsed = time.time() - start
        cache_times.append(elapsed)
        print(f"   第 {i+1} 次: {elapsed:.4f}秒")
    
    avg_cache = sum(cache_times) / len(cache_times)
    print(f"   平均耗时: {avg_cache:.4f}秒")
    
    # 总结
    print(f"\n" + "=" * 60)
    print(f"        性能总结")
    print(f"=" * 60)
    print(f"📊 串行获取: {avg_serial:.2f}秒")
    print(f"🚀 批量并发: {avg_batch:.2f}秒 (提升 {(avg_serial/avg_batch):.1f}x)")
    print(f"💾 缓存命中: {avg_cache:.4f}秒 (提升 {(avg_serial/avg_cache):.0f}x)")
    print("=" * 60 + "\n")
    
    return {
        'serial_avg': avg_serial,
        'batch_avg': avg_batch,
        'cache_avg': avg_cache,
        'speedup_batch': avg_serial / avg_batch,
        'speedup_cache': avg_serial / avg_cache
    }
# app/portfolio/price_service.py
import logging
import time
import random
import pandas as pd
from typing import Optional, Tuple
from datetime import datetime, timezone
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
        
    def get_etf_price_with_change(self, symbol: str, max_retries: int = 2) -> Tuple[Optional[float], Optional[float], Optional[float]]:
        """获取 ETF 价格和涨跌幅"""
        if symbol not in self.etf_mapping:
            logger.warning(f"未知的 ETF 代码: {symbol}")
            mock_price = self._get_mock_price(symbol)
            return mock_price, 0.0, 0.0
            
        ak_code = self.etf_mapping[symbol]
        
        for attempt in range(max_retries):
            try:
                # 方法1: 使用 fund_etf_category_sina 获取实时价格和涨跌幅
                price, change, percent = self._get_from_category_sina(ak_code)
                if price is not None:
                    logger.info(f"AKShare获取价格成功 {symbol}: {price}")
                    return price, change, percent
                    
                # 方法2: 使用 fund_etf_hist_sina 获取最新收盘价
                price = self._get_from_hist_sina(ak_code)
                if price is not None:
                    logger.info(f"AKShare获取价格成功 {symbol}: {price}")
                    return price, 0.0, 0.0  # 历史数据没有实时涨跌幅
                    
            except Exception as e:
                logger.debug(f"尝试 {attempt + 1} 失败 {symbol}: {e}")
                
            if attempt < max_retries - 1:
                wait_time = random.uniform(1, 3)
                logger.info(f"等待 {wait_time:.1f}秒后重试 {symbol}...")
                time.sleep(wait_time)
        
        # 所有尝试都失败，返回模拟价格
        mock_price = self._get_mock_price(symbol)
        logger.info(f"AKShare获取价格失败 {symbol}，使用模拟价格: {mock_price}")
        return mock_price, 0.0, 0.0
    
    def _get_from_category_sina(self, ak_code: str) -> Tuple[Optional[float], Optional[float], Optional[float]]:
        """从 fund_etf_category_sina 获取实时价格和涨跌幅"""
        try:
            etf_data = ak.fund_etf_category_sina(symbol='ETF基金')
            if not etf_data.empty:
                result = etf_data[etf_data['代码'] == ak_code]
                if not result.empty:
                    price = result['最新价'].iloc[0] if '最新价' in result.columns and pd.notna(result['最新价'].iloc[0]) else None
                    change = result['涨跌额'].iloc[0] if '涨跌额' in result.columns and pd.notna(result['涨跌额'].iloc[0]) else 0.0
                    percent = result['涨跌幅'].iloc[0] if '涨跌幅' in result.columns and pd.notna(result['涨跌幅'].iloc[0]) else 0.0
                    
                    if price is not None:
                        return float(price), float(change), float(percent)
        except Exception as e:
            logger.debug(f"fund_etf_category_sina 失败: {e}")
        return None, None, None
    
    def _get_from_hist_sina(self, ak_code: str) -> Optional[float]:
        """从 fund_etf_hist_sina 获取最新收盘价"""
        try:
            hist_data = ak.fund_etf_hist_sina(symbol=ak_code)
            if not hist_data.empty and 'close' in hist_data.columns:
                latest_price = hist_data['close'].iloc[-1]
                if pd.notna(latest_price):
                    return float(latest_price)
        except Exception as e:
            logger.debug(f"fund_etf_hist_sina 失败: {e}")
        return None
    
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
            '510330.XSHG': 9.3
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
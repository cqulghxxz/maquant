# app/portfolio/monitor.py
import logging
import time
import threading
from datetime import datetime
from .price_service import update_realtime_prices
from .calculator import calculate_all_portfolio_metrics

logger = logging.getLogger(__name__)

class PortfolioMonitor:
    """投资组合监控器 - 扩展监控功能"""
    
    def __init__(self):
        self.is_monitoring = False
        self.monitor_thread = None
        self.last_price_update = datetime.now()
        self.last_metrics_update = datetime.now()
    
    def start_monitoring(self):
        """启动组合监控"""
        if self.is_monitoring:
            logger.warning("组合监控已在运行中")
            return
        
        self.is_monitoring = True
        self.monitor_thread = threading.Thread(target=self._monitor_loop, daemon=True)
        self.monitor_thread.start()
        logger.info("投资组合监控启动成功")
    
    def stop_monitoring(self):
        """停止组合监控"""
        self.is_monitoring = False
        if self.monitor_thread:
            self.monitor_thread.join(timeout=5)
        logger.info("投资组合监控已停止")
    
    def _monitor_loop(self):
        """监控循环 - 包含定时任务逻辑"""
        while self.is_monitoring:
            try:
                current_time = datetime.now()
                
                # 监控规则：每5分钟更新价格
                if (current_time - self.last_price_update).total_seconds() >= 300:
                    logger.info("监控器：执行价格更新...")
                    if update_realtime_prices():
                        self.last_price_update = current_time
                    else:
                        logger.error("监控器：价格更新失败")
                
                # 监控规则：每10分钟计算指标
                if (current_time - self.last_metrics_update).total_seconds() >= 600:
                    logger.info("监控器：执行组合指标计算...")
                    if calculate_all_portfolio_metrics():
                        self.last_metrics_update = current_time
                    else:
                        logger.error("监控器：组合指标计算失败")
                
                time.sleep(60)  # 监控检查频率
                
            except Exception as e:
                logger.error(f"组合监控执行失败: {e}")
                time.sleep(60)

# 全局监控器实例
portfolio_monitor = PortfolioMonitor()

def start_portfolio_monitoring():
    """启动投资组合监控"""
    portfolio_monitor.start_monitoring()

def stop_portfolio_monitoring():
    """停止投资组合监控"""
    portfolio_monitor.stop_monitoring()
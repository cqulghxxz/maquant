"""
定时任务调度器 - 价格自动更新

功能：
- 每3分钟自动更新ETF实时价格到数据库
- 支持交易时段查看系统表现

调度间隔：
- 价格更新: 3分钟 (180秒)
"""

import logging
import threading
import time
from typing import Optional

logger = logging.getLogger(__name__)


class PriceUpdateScheduler:
    """
    价格更新调度器

    使用线程定时器实现定期更新，不阻塞主进程

    Attributes:
        interval: 更新间隔（秒）
        _timer: 定时器线程
        _running: 运行状态
    """

    def __init__(self, interval: int = 180):
        """
        初始化调度器

        Args:
            interval: 更新间隔（秒），默认180秒（3分钟）
        """
        self.interval = interval
        self._timer: Optional[threading.Timer] = None
        self._running = False
        self._counter = 0

    def _update_prices(self):
        """执行价格更新（内部方法）"""
        if not self._running:
            return

        self._counter += 1
        from .portfolio import get_portfolio_service

        try:
            logger.info(f"[Scheduler] 第{self._counter}次价格更新开始...")
            success = get_portfolio_service().update_prices_and_portfolios()
            if success:
                logger.info(f"[Scheduler] 价格更新成功")
            else:
                logger.warning(f"[Scheduler] 价格更新失败")
        except Exception as e:
            logger.error(f"[Scheduler] 价格更新异常: {e}")

        # 安排下一次执行
        if self._running:
            self._schedule_next()

    def _schedule_next(self):
        """安排下一次执行"""
        self._timer = threading.Timer(self.interval, self._update_prices)
        self._timer.daemon = True
        self._timer.start()

    def start(self):
        """启动调度器"""
        if self._running:
            logger.warning("[Scheduler] 调度器已在运行中")
            return

        self._running = True
        self._counter = 0
        logger.info(f"[Scheduler] 调度器启动，间隔{self.interval}秒")

        # 立即执行一次
        self._update_prices()

    def stop(self):
        """停止调度器"""
        self._running = False
        if self._timer:
            self._timer.cancel()
            self._timer = None
        logger.info("[Scheduler] 调度器已停止")

    def is_running(self) -> bool:
        """检查调度器是否运行中"""
        return self._running


# 全局调度器实例
_price_scheduler: Optional[PriceUpdateScheduler] = None


def start_price_scheduler(interval: int = 180):
    """
    启动价格更新调度器

    Args:
        interval: 更新间隔（秒），默认180秒（3分钟）
    """
    global _price_scheduler
    if _price_scheduler is None:
        _price_scheduler = PriceUpdateScheduler(interval)
    _price_scheduler.start()


def stop_price_scheduler():
    """停止价格更新调度器"""
    global _price_scheduler
    if _price_scheduler:
        _price_scheduler.stop()


def get_price_scheduler() -> Optional[PriceUpdateScheduler]:
    """获取调度器实例"""
    return _price_scheduler

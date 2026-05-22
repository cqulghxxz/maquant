# app/portfolio/monitor.py
"""
投资组合监控器 - 投资宪法V3.3第五章5.1节实现
日终自动执行评估并通过微信推送服务发送关键信号
"""

import logging
import time
import threading
from datetime import datetime, time as dt_time, date
from decimal import Decimal
from typing import Dict, Any, List, Optional

from .price_service import update_realtime_prices
from .calculator import calculate_all_portfolio_metrics
from app.signal_engine.core import SignalDecisionEngine, get_signal_engine
from app.messaging.wechat_pusher import WeChatPusher

logger = logging.getLogger(__name__)


class PortfolioMonitor:
    """投资组合监控器 - V3.3版本"""

    # 日终检查时间 (A股收盘后)
    DAILY_CHECK_TIME = dt_time(15, 30)  # 15:30

    # 定时检查时间点
    SCHEDULED_DATES = {
        'annual': (12, 30),  # 年度再平衡
        'q2': (4, 1),        # 第二季度
        'q3': (7, 1),        # 第三季度
        'q4': (10, 1),       # 第四季度
    }

    def __init__(self):
        self.is_monitoring = False
        self.monitor_thread = None
        self.last_price_update = datetime.now()
        self.last_metrics_update = datetime.now()
        self.last_daily_check = None
        self.signal_engine = get_signal_engine()
        self.wechat_pusher = WeChatPusher()

    def start_monitoring(self):
        """启动组合监控"""
        if self.is_monitoring:
            logger.warning("组合监控已在运行中")
            return

        self.is_monitoring = True
        self.monitor_thread = threading.Thread(target=self._monitor_loop, daemon=True)
        self.monitor_thread.start()
        logger.info("投资组合监控启动成功 (V3.3)")

    def stop_monitoring(self):
        """停止组合监控"""
        self.is_monitoring = False
        if self.monitor_thread:
            self.monitor_thread.join(timeout=5)
        logger.info("投资组合监控已停止")

    def _monitor_loop(self):
        """监控循环"""
        while self.is_monitoring:
            try:
                current_time = datetime.now()
                today = date.today()

                # 1. 价格更新 (每5分钟)
                if (current_time - self.last_price_update).total_seconds() >= 300:
                    logger.info("监控器: 执行价格更新...")
                    if update_realtime_prices():
                        self.last_price_update = current_time
                    else:
                        logger.error("监控器: 价格更新失败")

                # 2. 指标计算 (每10分钟)
                if (current_time - self.last_metrics_update).total_seconds() >= 600:
                    logger.info("监控器: 执行组合指标计算...")
                    if calculate_all_portfolio_metrics():
                        self.last_metrics_update = current_time
                    else:
                        logger.error("监控器: 组合指标计算失败")

                # 3. 日终检查 (每天15:30执行一次)
                if self._is_daily_check_time(current_time) and self.last_daily_check != today:
                    logger.info("监控器: 执行日终评估...")
                    self._execute_daily_check()
                    self.last_daily_check = today

                # 4. 检查定时再平衡触发
                self._check_scheduled_rebalancing(today)

                time.sleep(60)  # 检查频率: 每分钟

            except Exception as e:
                logger.error(f"组合监控执行失败: {e}")
                time.sleep(60)

    def _is_daily_check_time(self, current_time: datetime) -> bool:
        """判断是否到达日终检查时间"""
        check_time = datetime.combine(current_time.date(), self.DAILY_CHECK_TIME)
        return current_time >= check_time

    def _execute_daily_check(self):
        """
        执行日终检查

        1. 获取组合数据
        2. 计算风险状态
        3. 生成信号并推送
        """
        try:
            logger.info("开始日终检查...")

            # 获取组合数据
            portfolio_data = self._get_portfolio_data()
            if not portfolio_data:
                logger.error("日终检查: 无法获取组合数据")
                return

            holdings = portfolio_data['holdings']
            cash_balance = Decimal(str(portfolio_data.get('cash_balance', 0)))
            historical_high = Decimal(str(portfolio_data.get('equity_historical_high', 0)))
            annual_rebalance_high = portfolio_data.get('annual_rebalance_high', {})

            # 执行日终评估
            result = self.signal_engine.daily_evaluation(
                portfolio_id=1,
                holdings=holdings,
                cash_balance=cash_balance,
                historical_high=historical_high,
                annual_rebalance_high=annual_rebalance_high
            )

            if result and 'error' not in result:
                logger.info(
                    f"日终评估完成: "
                    f"信号数={result.get('signal_count', 0)}, "
                    f"风险等级={result.get('risk_status', {}).get('overall_risk_level', 'NORMAL')}"
                )

                # 推送日报
                self._push_daily_report(portfolio_data, result)

            else:
                logger.error(f"日终评估失败: {result.get('error', '未知错误')}")

        except Exception as e:
            logger.error(f"日终检查执行失败: {e}")

    def _check_scheduled_rebalancing(self, today: date):
        """检查定时再平衡触发"""
        try:
            month, day = today.month, today.day

            # 检查是否需要执行定时再平衡
            should_trigger = False

            if month == 12 and day == 30:
                logger.info("检测到年度再平衡日: 12月30日")
                should_trigger = True
            elif month in [4, 7, 10] and day == 1:
                logger.info(f"检测到季度定投日: {month}月1日")
                should_trigger = True

            if should_trigger:
                portfolio_data = self._get_portfolio_data()
                if portfolio_data:
                    holdings = portfolio_data['holdings']
                    cash_balance = Decimal(str(portfolio_data.get('cash_balance', 0)))

                    signal = self.signal_engine.check_scheduled_rebalancing(
                        holdings, cash_balance
                    )

                    if signal:
                        logger.info(f"定时再平衡信号已生成: {signal['source']}")

        except Exception as e:
            logger.error(f"检查定时再平衡失败: {e}")

    def _get_portfolio_data(self) -> Optional[Dict[str, Any]]:
        """
        获取组合数据

        这里应该从数据库获取真实数据，当前为简化实现
        """
        try:
            from services.database import get_db_connection

            conn = get_db_connection()
            if not conn:
                return None

            cursor = conn.cursor(dictionary=True)

            # 获取持仓数据
            cursor.execute("""
                SELECT ph.etf_code, se.etf_name,
                       ph.quantity, ph.avg_cost,
                       COALESCE(e.current_price, ph.avg_cost) as current_price,
                       COALESCE(e.current_price, ph.avg_cost) * ph.quantity as current_value
                FROM portfolio_holdings ph
                JOIN strategic_etfs se ON ph.etf_id = se.id
                LEFT JOIN etf_prices e ON se.etf_code = e.etf_code
                WHERE ph.portfolio_id = 1
            """)

            holdings = [
                {
                    'etf_code': row['etf_code'],
                    'etf_name': row['etf_name'],
                    'quantity': row['quantity'],
                    'avg_cost': float(row['avg_cost']),
                    'current_price': float(row['current_price']),
                    'current_value': float(row['current_value'])
                }
                for row in cursor.fetchall()
            ]

            # 获取现金余额
            cursor.execute("""
                SELECT total_balance FROM cash_accounts WHERE portfolio_id = 1
            """)
            cash_result = cursor.fetchone()
            cash_balance = cash_result['total_balance'] if cash_result else 0

            # 获取权益类历史最高
            cursor.execute("""
                SELECT MAX(equity_value) as high FROM equity_history WHERE portfolio_id = 1
            """)
            hist_result = cursor.fetchone()
            equity_historical_high = hist_result['high'] if hist_result and hist_result['high'] else 0

            cursor.close()
            conn.close()

            return {
                'holdings': holdings,
                'cash_balance': cash_balance,
                'equity_historical_high': equity_historical_high,
                'annual_rebalance_high': {}  # 需要从配置表获取
            }

        except Exception as e:
            logger.error(f"获取组合数据失败: {e}")
            return None

    def _push_daily_report(
        self,
        portfolio_data: Dict[str, Any],
        evaluation_result: Dict[str, Any]
    ):
        """推送每日报告"""
        try:
            total_assets = evaluation_result.get('total_assets', 0)
            risk_status = evaluation_result.get('risk_status', {})
            signal_count = evaluation_result.get('signal_count', 0)

            self.wechat_pusher.push_daily_report(
                portfolio_summary={
                    'total_assets': total_assets,
                    'daily_change': 0,  # 需要计算
                    'holdings_count': len(portfolio_data.get('holdings', []))
                },
                risk_status=risk_status,
                rebalance_status={
                    'message': f"今日生成{signal_count}个信号"
                }
            )

        except Exception as e:
            logger.error(f"推送日报失败: {e}")

    def trigger_manual_daily_check(self):
        """手动触发日终检查"""
        logger.info("手动触发日终检查...")
        self._execute_daily_check()


# 全局监控器实例
portfolio_monitor = PortfolioMonitor()


def start_portfolio_monitoring():
    """启动投资组合监控"""
    portfolio_monitor.start_monitoring()


def stop_portfolio_monitoring():
    """停止投资组合监控"""
    portfolio_monitor.stop_monitoring()


def trigger_daily_check():
    """手动触发日终检查"""
    portfolio_monitor.trigger_manual_daily_check()

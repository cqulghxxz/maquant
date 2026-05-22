# app/messaging/wechat_pusher.py
"""
微信推送服务 - 投资宪法V3.3第五章5.1节实现
MAQuant通过微信推送服务发送关键信号
"""

from typing import Dict, Any, List, Optional
import logging
import requests
import os
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class MessageType(Enum):
    """消息类型"""
    OBSERVATION = "OBSERVATION"           # 观察信号
    REBALANCE = "REBALANCE"               # 再平衡信号
    RISK_ALERT = "RISK_ALERT"             # 风控信号
    GRID_EVENT = "GRID_EVENT"             # 网格事件
    DAILY_REPORT = "DAILY_REPORT"         # 日报


class WeChatPusher:
    """微信推送服务"""

    def __init__(self):
        self.enabled = os.getenv('WECHAT_PUSH_ENABLED', 'false').lower() == 'true'
        self.webhook_url = os.getenv('WECHAT_WEBHOOK_URL', '')
        self.api_url = os.getenv('WECHAT_API_URL', '')

        if self.enabled:
            logger.info("微信推送服务已启用")
        else:
            logger.info("微信推送服务未启用 (WECHAT_PUSH_ENABLED=false)")

    def push_message(self, message: str, msg_type: MessageType = MessageType.OBSERVATION) -> bool:
        """
        推送消息

        Args:
            message: 消息内容
            msg_type: 消息类型

        Returns:
            是否推送成功
        """
        if not self.enabled:
            logger.debug(f"微信推送未启用，消息: {message[:50]}...")
            return False

        try:
            payload = {
                'msgtype': 'text',
                'text': {
                    'content': f"[{msg_type.value}] {message}"
                }
            }

            if self.webhook_url:
                response = requests.post(
                    self.webhook_url,
                    json=payload,
                    timeout=10
                )
                success = response.status_code == 200
                if success:
                    logger.info(f"微信推送成功: {msg_type.value}")
                else:
                    logger.error(f"微信推送失败: {response.status_code}")
                return success

            logger.warning("微信推送URL未配置")
            return False

        except Exception as e:
            logger.error(f"微信推送异常: {e}")
            return False

    def push_rebalance_signal(
        self,
        signal_type: str,
        orders: List[Dict[str, Any]],
        total_assets: float,
        trigger_reason: str = ""
    ) -> bool:
        """
        推送再平衡信号

        Args:
            signal_type: THRESHOLD | ANNUAL | QUARTERLY
            orders: 操作订单列表
            total_assets: 总资产
            trigger_reason: 触发原因
        """
        if not orders:
            return self.push_observation_signal("当前无需操作，所有资产权重均在容忍区间内。")

        # 构建消息
        signal_names = {
            'THRESHOLD': '阈值再平衡',
            'ANNUAL': '年度再平衡',
            'QUARTERLY': '季度定投再平衡'
        }
        signal_name = signal_names.get(signal_type, signal_type)

        header = f"📊 {signal_name}信号触发\n"
        header += f"⏰ {datetime.now().strftime('%Y-%m-%d %H:%M')}\n"
        header += f"💰 总资产: ¥{total_assets:,.2f}\n"

        if trigger_reason:
            header += f"📋 原因: {trigger_reason}\n"

        header += "\n📝 操作清单:\n"

        for i, order in enumerate(orders, 1):
            action_emoji = "🟢 买入" if order['action'] == 'BUY' else "🔴 卖出"
            header += f"{i}. {action_emoji} {order['etf_code']}\n"
            header += f"   金额: ¥{order['amount']:,.2f}\n"
            header += f"   限价: ¥{order['limit_price']:.3f}\n"

        header += "\n⏱ 执行时间: 10:30-11:00 或 14:00-14:30"
        header += "\n📌 请在MAQuant确认执行结果"

        return self.push_message(header, MessageType.REBALANCE)

    def push_risk_alert(
        self,
        alert_level: str,
        alert_reason: str,
        suggested_action: str,
        affected_etfs: List[str] = None
    ) -> bool:
        """
        推送风险预警

        Args:
            alert_level: YELLOW | ORANGE | RED
            alert_reason: 预警原因
            suggested_action: 建议动作
            affected_etfs: 受影响ETF列表
        """
        level_emoji = {
            'YELLOW': '🟡',
            'ORANGE': '🟠',
            'RED': '🔴'
        }
        emoji = level_emoji.get(alert_level, '⚠️')

        message = f"{emoji} 风控信号 - {alert_level}预警\n"
        message += f"⏰ {datetime.now().strftime('%Y-%m-%d %H:%M')}\n"
        message += f"\n📋 触发原因:\n{alert_reason}\n"

        if affected_etfs:
            message += f"\n🎯 受影响标的:\n{', '.join(affected_etfs)}\n"

        message += f"\n✅ 规定动作:\n{suggested_action}\n"
        message += "\n⚠️ 请立即处理！"

        return self.push_message(message, MessageType.RISK_ALERT)

    def push_observation_signal(self, content: str) -> bool:
        """推送观察信号(无需操作)"""
        message = f"👁 观察信号\n"
        message += f"⏰ {datetime.now().strftime('%Y-%m-%d %H:%M')}\n"
        message += f"\n{content}"
        return self.push_message(message, MessageType.OBSERVATION)

    def push_grid_event(
        self,
        event_type: str,
        grid_info: Dict[str, Any]
    ) -> bool:
        """
        推送网格事件

        Args:
            event_type: INITIALIZED | BROKEN | MERGED | RESET
            grid_info: 网格信息
        """
        event_names = {
            'INITIALIZED': '网格启动',
            'BROKEN': '网格破网',
            'MERGED': '网格合并',
            'RESET': '网格重置'
        }
        event_name = event_names.get(event_type, event_type)

        message = f"📈 网格{event_name}\n"
        message += f"⏰ {datetime.now().strftime('%Y-%m-%d %H:%M')}\n"
        message += f"\n标的: {grid_info.get('etf_code', 'N/A')}\n"
        message += f"基准价: ¥{grid_info.get('baseline_price', 0):.3f}\n"
        message += f"当前价: ¥{grid_info.get('current_price', 0):.3f}\n"

        if event_type == 'BROKEN':
            message += "\n🔔 网格已破网，持仓已合并回主组合\n"

        return self.push_message(message, MessageType.GRID_EVENT)

    def push_daily_report(
        self,
        portfolio_summary: Dict[str, Any],
        risk_status: Dict[str, Any],
        rebalance_status: Dict[str, Any]
    ) -> bool:
        """
        推送每日报告
        """
        message = f"📈 MAQuant日报\n"
        message += f"⏰ {datetime.now().strftime('%Y-%m-%d')}\n"
        message += f"\n💼 组合概览:\n"
        message += f"  总资产: ¥{portfolio_summary.get('total_assets', 0):,.2f}\n"
        message += f"  今日涨跌: {portfolio_summary.get('daily_change', 0):+.2f}%\n"

        if risk_status.get('alert_level'):
            message += f"\n⚠️ 风险状态: {risk_status['alert_level']}\n"
        else:
            message += f"\n✅ 风险状态: 正常\n"

        message += f"\n📊 再平衡状态:\n"
        message += f"  {rebalance_status.get('message', '无需操作')}\n"

        return self.push_message(message, MessageType.DAILY_REPORT)


# 全局推送实例
wechat_pusher = WeChatPusher()


def get_wechat_pusher() -> WeChatPusher:
    """获取微信推送实例"""
    return wechat_pusher

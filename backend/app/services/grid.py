"""
网格策略服务 + 微信推送服务

功能说明：
- 网格策略：
  - GridStatus：网格状态（NORMAL/BROKEN/PAUSED）
  - GridState：网格运行状态管理
  - GridConfig：网格参数配置（7格、±15%、破网20%）
  - GridStrategyEngine：网格策略引擎，标的遴选与破网检查

- 微信推送：
  - MessageType：消息类型（再平衡/风控/日报/观察）
  - WeChatPusher：微信推送服务

使用方法：
    # 检查网格是否破网
    is_broken = GridStrategyEngine.check_breakage(grid_state)

    # 推送微信消息
    pusher = WeChatPusher()
    pusher.push_rebalance_signal({'level': 'L3', 'message': '阈值再平衡'})
"""

from enum import Enum
from typing import Dict, Optional
from datetime import datetime
import logging

logger = logging.getLogger(__name__)


# ========== 网格策略 ==========

class GridStatus(Enum):
    """
    网格状态枚举

    - NORMAL: 网格正常运行
    - BROKEN: 网格已破（价格超出±20%）
    - PAUSED: 网格暂停
    """
    NORMAL = "NORMAL"
    BROKEN = "BROKEN"  # 破网
    PAUSED = "PAUSED"


class GridState:
    """
    网格运行状态

    Attributes:
        etf_code: 网格标的ETF代码
        reference_price: 基准价格（网格建立时的价格）
        current_price: 当前价格
        status: 网格状态（GridStatus枚举）
        last_update: 最后更新时间
    """
    def __init__(self, etf_code: str, current_price: float):
        self.etf_code = etf_code
        self.reference_price = current_price
        self.current_price = current_price
        self.status = GridStatus.NORMAL
        self.last_update = datetime.now()


class GridConfig:
    """
    网格策略配置

    Attributes:
        GRID_COUNT: 网格数量（默认7格）
        PRICE_RANGE: 价格波动范围（默认±15%）
        BROKEN_THRESHOLD: 破网阈值（默认20%）
    """
    GRID_COUNT = 7
    PRICE_RANGE = 0.15  # ±15%
    BROKEN_THRESHOLD = 0.20  # 破网阈值20%


class GridStrategyEngine:
    """
    网格策略引擎

    功能：
    - 选择网格标的（向负偏离最大的ETF倾斜）
    - 检查网格是否破网（价格波动超过20%）
    - 管理网格生命周期

    Usage:
        is_broken = GridStrategyEngine.check_breakage(grid_state)
        target = GridStrategyEngine.select_target(grid_state, deviation)
    """
    
    @staticmethod
    def select_target(grid_state: Dict, deviation: float) -> Optional[str]:
        """选择网格标"""
        if deviation > GridConfig.BROKEN_THRESHOLD:
            return grid_state.get('etf_code')
        return None
    
    @staticmethod
    def check_breakage(grid_state: Dict) -> bool:
        """检查是否破网"""
        if not grid_state:
            return False
        
        current = grid_state.get('current_price', 0)
        reference = grid_state.get('reference_price', current)
        
        if reference == 0:
            return False
        
        change = abs((current - reference) / reference)
        return change > GridConfig.BROKEN_THRESHOLD


# ========== 微信推送 ==========

class MessageType(Enum):
    """消息类型"""
    REBALANCE = "REBALANCE"
    RISK_WARNING = "RISK_WARNING"
    DAILY_REPORT = "DAILY_REPORT"
    OBSERVE = "OBSERVE"


class WeChatPusher:
    """微信推送服务"""
    
    def __init__(self):
        self.enabled = False
        self.webhook_url = None
        logger.info("微信推送服务初始化")
    
    def configure(self, webhook_url: str):
        """配置webhook"""
        self.webhook_url = webhook_url
        self.enabled = bool(webhook_url)
        logger.info(f"微信推送配置: {'已启用' if self.enabled else '未启用'}")
    
    def push_message(self, message_type: MessageType, content: Dict) -> bool:
        """推送消息"""
        if not self.enabled:
            logger.debug(f"微信推送未启用，跳过 {message_type.value}")
            return False
        
        # TODO: 实现实际推送逻辑
        logger.info(f"推送消息 [{message_type.value}]: {content.get('message', '')}")
        return True
    
    def push_rebalance_signal(self, signal_data: Dict) -> bool:
        """推送再平衡信号"""
        return self.push_message(MessageType.REBALANCE, {
            'message': f"再平衡信号: {signal_data.get('level', 'N/A')}",
            **signal_data
        })
    
    def push_risk_warning(self, alert_level: str, drawdown: float) -> bool:
        """推送风险警告"""
        return self.push_message(MessageType.RISK_WARNING, {
            'message': f"风险预警: {alert_level}",
            'drawdown': drawdown
        })


# 全局实例
wechat_pusher = WeChatPusher()

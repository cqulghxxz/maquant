"""
MAQuant Services - 简化的核心业务服务
"""

from .config import (
    StrategicConfig,
    StrategicAsset,
    ETFCategory,
)

from .portfolio import (
    PriceService,
    PortfolioCalculator,
    fetch_realtime_price_akshare,
    update_realtime_prices,
)

from .rebalancing import (
    RebalancingCalculator,
    RebalanceType,
)

from .risk import (
    DrawdownCalculator,
    AlertLevel,
    calculate_portfolio_risk,
)

from .signal import (
    SignalDecisionEngine,
    SignalLevel,
    TriggerSource,
)

from .grid import (
    GridStrategyEngine,
    GridConfig,
    GridState,
    GridStatus,
)

from .wechat import (
    WeChatPusher,
    MessageType,
)

__all__ = [
    # Config
    'StrategicConfig',
    'StrategicAsset',
    'ETFCategory',
    # Portfolio
    'PriceService',
    'PortfolioCalculator',
    'fetch_realtime_price_akshare',
    'update_realtime_prices',
    # Rebalancing
    'RebalancingCalculator',
    'RebalanceType',
    # Risk
    'DrawdownCalculator',
    'AlertLevel',
    'calculate_portfolio_risk',
    # Signal
    'SignalDecisionEngine',
    'SignalLevel',
    'TriggerSource',
    # Grid
    'GridStrategyEngine',
    'GridConfig',
    'GridState',
    'GridStatus',
    # WeChat
    'WeChatPusher',
    'MessageType',
]

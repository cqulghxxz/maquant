"""
交易执行模块
负责处理MAQuant系统的交易执行
"""

from .order_service import OrderService
from .execution_service import TradeExecutionService
from .routes import trading_bp

__all__ = ['OrderService', 'TradeExecutionService', 'trading_bp']

__version__ = '1.0.0'
__description__ = 'MAQuant交易执行模块'
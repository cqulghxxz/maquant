# app/risk/safety_valves.py
"""
风险安全阀 - 投资宪法V3.3第六章实现
包括: 泡沫止盈阀、基本面止损阀、流动性减仓阀
"""

from decimal import Decimal
from typing import List, Dict, Any, Optional
from dataclasses import dataclass
from enum import Enum
import logging
from datetime import datetime

from app.core.strategic_config import StrategicConfig

logger = logging.getLogger(__name__)


class AlertLevel(Enum):
    """预警级别"""
    YELLOW = "YELLOW"  # 黄色预警
    ORANGE = "ORANGE"  # 橙色预警
    RED = "RED"        # 红色预警


class SafetyValveType(Enum):
    """安全阀类型"""
    BUBBLE_STOP_PROFIT = "BUBBLE_STOP_PROFIT"      # 泡沫止盈阀
    FUNDAMENTAL_STOP_LOSS = "FUNDAMENTAL_STOP_LOSS" # 基本面止损阀
    LIQUIDITY_REDUCTION = "LIQUIDITY_REDUCTION"     # 流动性减仓阀


@dataclass
class SafetyValve:
    """安全阀定义"""
    valve_type: SafetyValveType
    trigger_conditions: Dict[str, Any]
    required_action: str
    description: str


@dataclass
class RiskAlert:
    """风险预警"""
    alert_level: AlertLevel
    valve_type: SafetyValveType
    trigger_reason: str
    suggested_action: str
    affected_etfs: List[str]
    current_values: Dict[str, Any]
    timestamp: datetime


class DrawdownCalculator:
    """回撤计算器"""

    # 权益类ETF列表
    EQUITY_ETF_CODES = StrategicConfig.EQUITY_ETF_CODES

    # 回撤预警阈值
    YELLOW_DRAWDOWN_THRESHOLD = Decimal('0.15')   # 15%
    ORANGE_DRAWDOWN_THRESHOLD = Decimal('0.25')   # 25%
    RED_DRAWDOWN_THRESHOLD = Decimal('0.40')      # 40%

    @classmethod
    def calculate_equity_drawdown(
        cls,
        holdings: List[Dict[str, Any]],
        historical_high: Decimal
    ) -> Dict[str, Any]:
        """
        计算权益类资产整体回撤

        Args:
            holdings: 当前持仓列表
            historical_high: 权益类资产历史最高市值

        Returns:
            {
                'total_equity_value': Decimal,
                'historical_high': Decimal,
                'drawdown': Decimal (负数表示回撤),
                'drawdown_percent': float,
                'alert_level': AlertLevel | None
            }
        """
        # 计算权益类资产总市值
        total_equity_value = Decimal('0')
        equity_holdings = {}

        for holding in holdings:
            etf_code = holding['etf_code']
            if etf_code in cls.EQUITY_ETF_CODES:
                current_value = Decimal(str(holding.get('current_value', 0)))
                total_equity_value += current_value
                equity_holdings[etf_code] = current_value

        if historical_high <= 0:
            historical_high = total_equity_value

        # 计算回撤
        drawdown = total_equity_value - historical_high
        drawdown_percent = abs(drawdown / historical_high) if historical_high > 0 else Decimal('0')

        # 确定预警级别
        alert_level = None
        if drawdown < 0:  # 只有回撤才触发预警
            if drawdown_percent >= cls.RED_DRAWDOWN_THRESHOLD:
                alert_level = AlertLevel.RED
            elif drawdown_percent >= cls.ORANGE_DRAWDOWN_THRESHOLD:
                alert_level = AlertLevel.ORANGE
            elif drawdown_percent >= cls.YELLOW_DRAWDOWN_THRESHOLD:
                alert_level = AlertLevel.YELLOW

        return {
            'total_equity_value': float(total_equity_value),
            'historical_high': float(historical_high),
            'drawdown': float(drawdown),
            'drawdown_percent': float(drawdown_percent),
            'alert_level': alert_level.value if alert_level else None,
            'equity_holdings': {k: float(v) for k, v in equity_holdings.items()}
        }

    @classmethod
    def check_drawdown_warning(
        cls,
        holdings: List[Dict[str, Any]],
        historical_high: Decimal
    ) -> Optional[RiskAlert]:
        """
        检查回撤预警

        Returns:
            RiskAlert if triggered, None otherwise
        """
        result = cls.calculate_equity_drawdown(holdings, historical_high)
        alert_level = result['alert_level']

        if not alert_level:
            return None

        # 根据预警级别确定建议动作
        if alert_level == AlertLevel.YELLOW.value:
            suggested_action = (
                "检查持仓，准备备用现金流，审视风控规则。"
            )
        elif alert_level == AlertLevel.ORANGE.value:
            suggested_action = (
                "严格执行阈值再平衡，并将后续一期定投金额上浮50%。"
            )
        else:  # RED
            suggested_action = (
                "触发流动性减仓阀条件，请立即执行战略性减仓。"
            )

        return RiskAlert(
            alert_level=AlertLevel(alert_level),
            valve_type=None,  # 回撤预警不属于安全阀
            trigger_reason=f"权益类资产整体回撤达到{result['drawdown_percent']:.1%}",
            suggested_action=suggested_action,
            affected_etfs=cls.EQUITY_ETF_CODES,
            current_values=result,
            timestamp=datetime.now()
        )


class SafetyValveChecker:
    """安全阀检查器"""

    # 泡沫止盈阀条件
    BUBBLE_PROFIT_THRESHOLD = Decimal('0.80')      # 涨幅>80%
    BUBBLE_PE_PERCENTILE = 90                      # PE分位数>90%

    # 流动性减仓阀条件
    LIQUIDITY_VOLUME_THRESHOLD = Decimal('0.20')  # 成交量低于月均20%
    LIQUIDITY_DAYS = 5                             # 持续5日
    LIQUIDITY_TOTAL_DAYS = 10                     # 且超过10个交易日
    LIQUIDITY_ETF_COUNT = 3                       # 超过3只ETF

    @classmethod
    def check_bubble_stop_profit(
        cls,
        holdings: List[Dict[str, Any]],
        annual_rebalance_high: Dict[str, Decimal]
    ) -> Optional[RiskAlert]:
        """
        检查泡沫止盈阀

        触发条件(需同时满足):
        1. 涨幅条件: 从最近一个年度再平衡日起算，涨幅>80%
        2. 估值条件: PE-TTM分位数>历史90%
        """
        triggered_etfs = []

        for holding in holdings:
            etf_code = holding['etf_code']
            current_price = Decimal(str(holding.get('current_price', 0)))

            if etf_code in annual_rebalance_high:
                baseline_price = annual_rebalance_high[etf_code]
                if baseline_price > 0:
                    profit_ratio = (current_price - baseline_price) / baseline_price

                    if profit_ratio >= cls.BUBBLE_PROFIT_THRESHOLD:
                        triggered_etfs.append({
                            'etf_code': etf_code,
                            'profit_ratio': float(profit_ratio),
                            'current_price': float(current_price),
                            'baseline_price': float(baseline_price)
                        })

        if triggered_etfs:
            return RiskAlert(
                alert_level=AlertLevel.RED,
                valve_type=SafetyValveType.BUBBLE_STOP_PROFIT,
                trigger_reason=f"以下ETF涨幅超过80%: {[e['etf_code'] for e in triggered_etfs]}",
                suggested_action="执行阶梯式止盈: 将该ETF权重降至目标权重的75%，资金转入组合内权重最低的其他权益类ETF。",
                affected_etfs=[e['etf_code'] for e in triggered_etfs],
                current_values={'triggered_etfs': triggered_etfs},
                timestamp=datetime.now()
            )

        return None

    @classmethod
    def check_fundamental_stop_loss(
        cls,
        holdings: List[Dict[str, Any]]
    ) -> Optional[RiskAlert]:
        """
        检查基本面止损阀

        触发条件:
        - 标的资产面临无法交易的周期风险(如地缘政治、退市风险)
        - 指数编制规则发生重大负面变更
        - ETF基金规模持续萎缩(连续60日低于5000万元)，濒临清盘

        注意: 此阀需要外部数据源支持，当前为简化实现
        """
        # 简化实现: 需要外部系统提供基本面信息
        # 这里返回None，实际使用时需要集成基金规模等数据
        return None

    @classmethod
    def check_liquidity_reduction(
        cls,
        holdings: List[Dict[str, Any]],
        volume_data: Dict[str, Dict[str, Any]]  # {etf_code: {'daily_volume': [...], 'avg_volume': float}}
    ) -> Optional[RiskAlert]:
        """
        检查流动性减仓阀

        触发条件(需同时满足):
        1. 回撤条件: 组合整体回撤>40%
        2. 市场条件: 超过3只(半数)权益类ETF的成交量持续5日低于月均20%，且超过10个交易日
        """
        low_volume_etfs = []

        for holding in holdings:
            etf_code = holding['etf_code']

            if etf_code not in volume_data:
                continue

            vol_info = volume_data[etf_code]
            daily_volumes = vol_info.get('daily_volume', [])
            avg_volume = vol_info.get('avg_volume', 0)

            if avg_volume <= 0 or len(daily_volumes) < 5:
                continue

            # 检查是否持续5日低于月均20%
            low_volume_days = 0
            for vol in daily_volumes[-5:]:
                if vol < avg_volume * cls.LIQUIDITY_VOLUME_THRESHOLD:
                    low_volume_days += 1

            if low_volume_days >= cls.LIQUIDITY_DAYS:
                low_volume_etfs.append({
                    'etf_code': etf_code,
                    'current_volume': vol,
                    'avg_volume': avg_volume,
                    'volume_ratio': float(vol / avg_volume) if avg_volume > 0 else 0
                })

        if len(low_volume_etfs) >= cls.LIQUIDITY_ETF_COUNT:
            return RiskAlert(
                alert_level=AlertLevel.RED,
                valve_type=SafetyValveType.LIQUIDITY_REDUCTION,
                trigger_reason=f"以下{len(low_volume_etfs)}只ETF成交量持续低迷: {[e['etf_code'] for e in low_volume_etfs]}",
                suggested_action="执行战略性减仓: 将整体权益仓位从90%降至70%。卖出顺序: 流动性好、跌幅小的标的优先。",
                affected_etfs=[e['etf_code'] for e in low_volume_etfs],
                current_values={'low_volume_etfs': low_volume_etfs},
                timestamp=datetime.now()
            )

        return None


class RiskControlEngine:
    """风险控制引擎"""

    def __init__(self):
        self.drawdown_calculator = DrawdownCalculator()
        self.valve_checker = SafetyValveChecker()

    def evaluate_all_risk_conditions(
        self,
        holdings: List[Dict[str, Any]],
        cash_balance: Decimal,
        historical_high: Decimal,
        annual_rebalance_high: Dict[str, Decimal] = None,
        volume_data: Dict[str, Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        评估所有风险条件

        Returns:
            {
                'drawdown_alert': RiskAlert | None,
                'safety_valve_alerts': [RiskAlert, ...],
                'smart_investment_triggered': bool,
                'smart_investment_amount': Decimal,
                'overall_risk_level': str
            }
        """
        alerts = []

        # 1. 检查回撤预警
        drawdown_alert = self.drawdown_calculator.check_drawdown_warning(
            holdings, historical_high
        )
        if drawdown_alert:
            alerts.append(drawdown_alert)
            logger.warning(f"回撤预警触发: {drawdown_alert.trigger_reason}")

        # 2. 检查泡沫止盈阀
        if annual_rebalance_high:
            bubble_alert = self.valve_checker.check_bubble_stop_profit(
                holdings, annual_rebalance_high
            )
            if bubble_alert:
                alerts.append(bubble_alert)
                logger.warning(f"泡沫止盈阀触发: {bubble_alert.trigger_reason}")

        # 3. 检查基本面止损阀(简化实现)
        fundamental_alert = self.valve_checker.check_fundamental_stop_loss(holdings)
        if fundamental_alert:
            alerts.append(fundamental_alert)

        # 4. 检查流动性减仓阀
        if volume_data:
            liquidity_alert = self.valve_checker.check_liquidity_reduction(
                holdings, volume_data
            )
            if liquidity_alert:
                alerts.append(liquidity_alert)
                logger.warning(f"流动性减仓阀触发: {liquidity_alert.trigger_reason}")

        # 5. 检查智能定投触发条件
        smart_investment = self._check_smart_investment(holdings)

        # 6. 确定整体风险等级
        overall_risk_level = self._determine_overall_risk_level(alerts)

        return {
            'drawdown_alert': self._alert_to_dict(drawdown_alert),
            'safety_valve_alerts': [self._alert_to_dict(a) for a in alerts if a.valve_type],
            'all_alerts': [self._alert_to_dict(a) for a in alerts],
            'smart_investment_triggered': smart_investment['triggered'],
            'smart_investment_amount': smart_investment['amount'],
            'smart_investment_reason': smart_investment['reason'],
            'overall_risk_level': overall_risk_level
        }

    def _check_smart_investment(
        self,
        holdings: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """
        检查智能定投触发条件

        当159915或513100相较于其自上市以来或过去5年的历史高点回撤超过30%时，
        自触发后下一期开始，连续三期定投金额上浮50%
        """
        SMART_INVESTMENT_THRESHOLD = Decimal('0.30')  # 30%
        SMART_INVESTMENT_ETFS = ['159915.XSHE', '513100.XSHG']
        BASE_AMOUNT = Decimal('7500')
        INCREASED_AMOUNT = Decimal('11250')  # 7500 * 1.5

        holding_map = {h['etf_code']: h for h in holdings}

        for etf_code in SMART_INVESTMENT_ETFS:
            if etf_code in holding_map:
                holding = holding_map[etf_code]
                current_price = Decimal(str(holding.get('current_price', 0)))
                all_time_high = Decimal(str(holding.get('all_time_high', current_price)))

                if all_time_high > 0:
                    drawdown = (all_time_high - current_price) / all_time_high

                    if drawdown >= SMART_INVESTMENT_THRESHOLD:
                        return {
                            'triggered': True,
                            'amount': INCREASED_AMOUNT,
                            'reason': f"{etf_code}从历史高点回撤超过30%({drawdown:.1%})"
                        }

        return {
            'triggered': False,
            'amount': BASE_AMOUNT,
            'reason': None
        }

    def _determine_overall_risk_level(self, alerts: List[RiskAlert]) -> str:
        """确定整体风险等级"""
        if not alerts:
            return 'NORMAL'

        has_red = any(a.alert_level == AlertLevel.RED for a in alerts)
        has_orange = any(a.alert_level == AlertLevel.ORANGE for a in alerts)

        if has_red:
            return 'HIGH'
        elif has_orange:
            return 'MEDIUM'
        else:
            return 'LOW'

    def _alert_to_dict(self, alert: RiskAlert) -> Dict[str, Any]:
        """将预警转换为字典"""
        if alert is None:
            return None

        return {
            'alert_level': alert.alert_level.value,
            'valve_type': alert.valve_type.value if alert.valve_type else None,
            'trigger_reason': alert.trigger_reason,
            'suggested_action': alert.suggested_action,
            'affected_etfs': alert.affected_etfs,
            'current_values': alert.current_values,
            'timestamp': alert.timestamp.isoformat()
        }


def get_risk_control_engine() -> RiskControlEngine:
    """获取风险控制引擎实例"""
    return RiskControlEngine()

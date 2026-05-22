# app/signal_engine/core.py
"""
信号决策引擎 - 投资宪法V3.3核心实现
支持L1-L4信号等级，与微信推送集成
"""

from decimal import Decimal
from typing import List, Dict, Any, Optional
import logging
from datetime import datetime, date
from enum import Enum

from app.rebalancing.calculator import RebalancingCalculator, RebalanceType
from app.risk.safety_valves import RiskControlEngine, AlertLevel, SafetyValveType
from app.messaging.wechat_pusher import WeChatPusher, MessageType

logger = logging.getLogger(__name__)


class SignalLevel(Enum):
    """
    信号等级 - V3.3设计
    L1: 紧急动用本金信号 (保留，暂不使用)
    L2: 极端情况安全阀信号 (泡沫止盈、基本面止损、流动性减仓)
    L3: 阈值再平衡信号 (权重突破容忍区间)
    L4: 定时再平衡信号 (年度/季度)
    L5: 回撤预警信号 (15%/25%预警)
    """
    L1 = "L1"  # 紧急动用本金信号 (保留)
    L2 = "L2"  # 极端情况安全阀信号
    L3 = "L3"  # 阈值再平衡信号
    L4 = "L4"  # 定时再平衡信号
    L5 = "L5"  # 回撤预警信号


class SystemState(Enum):
    """系统状态"""
    NORMAL = "NORMAL"          # 正常
    PENDING = "PENDING"        # 待执行
    EXECUTING = "EXECUTING"   # 执行中
    EMERGENCY = "EMERGENCY"   # 紧急


class TriggerSource(Enum):
    """触发来源"""
    REBALANCE_THRESHOLD = "REBALANCE_THRESHOLD"      # 阈值再平衡
    REBALANCE_ANNUAL = "REBALANCE_ANNUAL"           # 年度再平衡
    REBALANCE_QUARTERLY = "REBALANCE_QUARTERLY"     # 季度再平衡
    SAFETY_VALVE_BUBBLE = "SAFETY_VALVE_BUBBLE"     # 泡沫止盈阀
    SAFETY_VALVE_FUNDAMENTAL = "SAFETY_VALVE_FUNDAMENTAL"  # 基本面止损阀
    SAFETY_VALVE_LIQUIDITY = "SAFETY_VALVE_LIQUIDITY"      # 流动性减仓阀
    DRAWDOWN_WARNING = "DRAWDOWN_WARNING"           # 回撤预警


class SignalDecisionEngine:
    """信号决策引擎 - V3.3核心"""

    def __init__(self):
        self.rebalancing_calc = RebalancingCalculator()
        self.risk_engine = RiskControlEngine()
        self.wechat_pusher = WeChatPusher()

    def daily_evaluation(
        self,
        portfolio_id: int,
        holdings: List[Dict[str, Any]],
        cash_balance: Decimal,
        historical_high: Decimal,
        annual_rebalance_high: Dict[str, Decimal] = None
    ) -> Dict[str, Any]:
        """
        日终评估 - 每日收盘后自动执行

        1. 获取组合持仓最新数据
        2. 计算各资产权重与偏离度
        3. 比对容忍区间与风控条件
        4. 生成信号并推送
        """
        try:
            logger.info(f"开始日终评估: portfolio_id={portfolio_id}")

            # 计算总资产
            total_securities = sum(
                Decimal(str(h.get('current_value', 0))) for h in holdings
            )
            total_assets = total_securities + cash_balance

            result = {
                'portfolio_id': portfolio_id,
                'total_assets': float(total_assets),
                'timestamp': datetime.now().isoformat(),
                'signals': [],
                'risk_status': None,
                'rebalance_status': None
            }

            # 1. 风险评估
            risk_result = self.risk_engine.evaluate_all_risk_conditions(
                holdings=holdings,
                cash_balance=cash_balance,
                historical_high=historical_high,
                annual_rebalance_high=annual_rebalance_high
            )
            result['risk_status'] = risk_result

            # 2. 权重偏离检查
            threshold_check = RebalancingCalculator.check_weight_thresholds(
                holdings, cash_balance
            )
            result['rebalance_status'] = threshold_check

            # 3. 生成信号
            signals = []

            # L5: 回撤预警
            if risk_result.get('drawdown_alert'):
                signal = self._create_signal(
                    level=SignalLevel.L5,
                    source=TriggerSource.DRAWDOWN_WARNING,
                    alert=risk_result['drawdown_alert']
                )
                signals.append(signal)
                self._push_signal(signal)

            # L2: 安全阀
            for alert in risk_result.get('safety_valve_alerts', []):
                valve_type = alert.get('valve_type')
                if valve_type == SafetyValveType.BUBBLE_STOP_PROFIT.value:
                    source = TriggerSource.SAFETY_VALVE_BUBBLE
                elif valve_type == SafetyValveType.FUNDAMENTAL_STOP_LOSS.value:
                    source = TriggerSource.SAFETY_VALVE_FUNDAMENTAL
                elif valve_type == SafetyValveType.LIQUIDITY_REDUCTION.value:
                    source = TriggerSource.SAFETY_VALVE_LIQUIDITY
                else:
                    source = TriggerSource.SAFETY_VALVE_BUBBLE

                signal = self._create_signal(
                    level=SignalLevel.L2,
                    source=source,
                    alert=alert
                )
                signals.append(signal)
                self._push_signal(signal)

            # L3: 阈值再平衡
            if threshold_check['needs_rebalance']:
                orders = RebalancingCalculator.calculate_rebalancing_orders(
                    holdings, cash_balance,
                    new_investment=Decimal('0'),
                    rebalance_type=RebalanceType.THRESHOLD.value
                )

                if orders:
                    signal = self._create_signal(
                        level=SignalLevel.L3,
                        source=TriggerSource.REBALANCE_THRESHOLD,
                        orders=orders,
                        trigger_data=threshold_check
                    )
                    signals.append(signal)
                    self._push_signal(signal)

            # 无信号时推送观察信号
            if not signals:
                self.wechat_pusher.push_observation_signal(
                    f"组合运行正常。\n"
                    f"总资产: ¥{total_assets:,.2f}\n"
                    f"所有资产权重均在容忍区间内。"
                )

            result['signals'] = [self._signal_to_dict(s) for s in signals]
            result['signal_count'] = len(signals)

            logger.info(f"日终评估完成: 生成{len(signals)}个信号")
            return result

        except Exception as e:
            logger.error(f"日终评估失败: {e}")
            return {'error': str(e)}

    def check_scheduled_rebalancing(self, holdings: List[Dict[str, Any]], cash_balance: Decimal) -> Optional[Dict[str, Any]]:
        """
        检查定时再平衡触发

        年度: 12月30日
        季度: 4月1日、7月1日、10月1日
        """
        today = date.today()
        month, day = today.month, today.day

        rebalance_type = None
        source = None

        # 年度再平衡: 12月30日
        if month == 12 and day == 30:
            rebalance_type = RebalanceType.ANNUAL.value
            source = TriggerSource.REBALANCE_ANNUAL

        # 季度定投: 4月1日、7月1日、10月1日
        elif (month in [4, 7, 10]) and day == 1:
            rebalance_type = RebalanceType.QUARTERLY.value
            source = TriggerSource.REBALANCE_QUARTERLY

        # 第一季度与年度合并: 12月30日已在上方处理

        if not rebalance_type:
            return None

        # 计算定投金额
        risk_result = self.risk_engine.evaluate_all_risk_conditions(
            holdings, cash_balance, Decimal('0')
        )

        if risk_result.get('smart_investment_triggered'):
            investment_amount = risk_result['smart_investment_amount']
            logger.info(f"智能定投触发: 金额={investment_amount}")
        else:
            investment_amount = Decimal('7500')

        # 计算再平衡订单
        total_securities = sum(
            Decimal(str(h.get('current_value', 0))) for h in holdings
        )
        total_assets = total_securities + cash_balance
        new_total_assets = total_assets + investment_amount

        orders = RebalancingCalculator.calculate_rebalancing_orders(
            holdings, cash_balance,
            new_investment=investment_amount,
            rebalance_type=rebalance_type
        )

        signal = self._create_signal(
            level=SignalLevel.L4,
            source=source,
            orders=orders,
            trigger_data={
                'rebalance_type': rebalance_type,
                'investment_amount': float(investment_amount),
                'total_assets': float(total_assets),
                'new_total_assets': float(new_total_assets),
                'smart_investment': risk_result.get('smart_investment_triggered', False),
                'smart_investment_reason': risk_result.get('smart_investment_reason')
            }
        )

        # 推送信号
        self._push_signal(signal)

        return self._signal_to_dict(signal)

    def _create_signal(
        self,
        level: SignalLevel,
        source: TriggerSource,
        orders: List[Dict[str, Any]] = None,
        alert: Dict[str, Any] = None,
        trigger_data: Dict[str, Any] = None
    ) -> Dict[str, Any]:
        """创建信号"""
        signal = {
            'level': level,
            'level_value': level.value,
            'source': source,
            'source_value': source.value,
            'orders': orders or [],
            'alert': alert,
            'trigger_data': trigger_data or {},
            'timestamp': datetime.now().isoformat(),
            'status': 'GENERATED'
        }
        return signal

    def _push_signal(self, signal: Dict[str, Any]):
        """推送信号到微信"""
        level = signal['level']
        source = signal['source']

        if level == SignalLevel.L5 or level == SignalLevel.L3:
            # 再平衡/预警信号
            self.wechat_pusher.push_rebalance_signal(
                signal_type=source.value.replace('REBALANCE_', ''),
                orders=signal['orders'],
                total_assets=signal['trigger_data'].get('total_assets', 0),
                trigger_reason=signal['alert']['trigger_reason'] if signal['alert'] else ''
            )

        elif level == SignalLevel.L2:
            # 安全阀信号
            alert = signal['alert']
            self.wechat_pusher.push_risk_alert(
                alert_level=alert['alert_level'],
                alert_reason=alert['trigger_reason'],
                suggested_action=alert['suggested_action'],
                affected_etfs=alert.get('affected_etfs', [])
            )

        elif level == SignalLevel.L4:
            # 定时再平衡
            trigger_data = signal['trigger_data']
            self.wechat_pusher.push_rebalance_signal(
                signal_type=trigger_data.get('rebalance_type', 'QUARTERLY'),
                orders=signal['orders'],
                total_assets=trigger_data.get('total_assets', 0),
                trigger_reason=f"{trigger_data.get('rebalance_type')} 定时执行"
            )

    def _signal_to_dict(self, signal: Dict[str, Any]) -> Dict[str, Any]:
        """将信号转换为字典"""
        return {
            'level': signal['level_value'],
            'source': signal['source_value'],
            'orders': signal['orders'],
            'alert': signal['alert'],
            'trigger_data': signal['trigger_data'],
            'timestamp': signal['timestamp'],
            'status': signal['status']
        }

    def evaluate_and_generate_signal(self, portfolio_id: int = 1) -> Optional[Dict[str, Any]]:
        """
        评估并生成信号 - 向后兼容方法
        """
        # 此方法已重构为 daily_evaluation
        logger.warning("evaluate_and_generate_signal 已重构，请使用 daily_evaluation")
        return None


# 全局实例
signal_engine = SignalDecisionEngine()


def get_signal_engine() -> SignalDecisionEngine:
    """获取信号引擎实例"""
    return signal_engine

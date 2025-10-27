# app/services/messaging/engine.py
from datetime import datetime, timedelta
import logging
from app import db
from app.models.message import MessageRecord
from app.models.portfolio import RebalanceSignal, RiskMonitor

logger = logging.getLogger(__name__)

class MessageEngine:
    def __init__(self):
        self.message_templates = {
            'REBALANCE_THRESHOLD': {
                'title': '🎯 再平衡提醒 - {etf_name}权重偏离',
                'content': {
                    'type': 'rebalance',
                    'etf_code': '{etf_code}',
                    'etf_name': '{etf_name}',
                    'current_weight': '{current_weight:.1%}',
                    'target_weight': '{target_weight:.1%}',
                    'deviation': '{deviation:.1%}',
                    'action_type': '{action_type}',
                    'adjustment_amount': '{adjustment_amount:,.0f}',
                    'action_list': [
                        {
                            'etf_code': '{etf_code}',
                            'action_type': '{action_type}',
                            'shares': '{shares}',
                            'planned_amount': '{adjustment_amount:,.0f}',
                            'current_price': '{current_price}'
                        }
                    ]
                },
                'priority': 'HIGH'
            },
            'RISK_DRAWDOWN': {
                'title': '🛡️ 风控警报 - 组合回撤{drawdown:.1%}',
                'content': {
                    'type': 'risk',
                    'risk_level': '{risk_level}',
                    'rule_code': 'DRAWDOWN_ALERT',
                    'trigger_data': {
                        'drawdown': '{drawdown:.1%}',
                        'peak_value': '{peak_value:,.0f}',
                        'current_value': '{current_value:,.0f}'
                    },
                    'suggested_actions': [
                        '严格执行阈值再平衡',
                        '下期定投金额上浮50%'
                    ]
                },
                'priority': 'URGENT'
            }
        }

    def create_rebalance_message(self, signal_id, deviations, total_value):
        """创建再平衡消息 - 收盘后推送"""
        try:
            # 获取再平衡信号
            signal = RebalanceSignal.query.get(signal_id)
            if not signal:
                logger.error(f"再平衡信号不存在: {signal_id}")
                return None

            # 生成消息ID
            message_id = f"REBALANCE_{datetime.now().strftime('%Y%m%d')}_{signal_id}"

            # 计算推送时间（次日开盘前）
            scheduled_time = self._calculate_market_open_time()

            # 渲染消息内容
            template = self.message_templates['REBALANCE_THRESHOLD']
            title = template['title'].format(
                etf_name=signal.etf.etf_name
            )
            
            # 计算交易份额
            current_price = signal.etf.current_price or 1.0
            shares = int(abs(signal.adjustment_amount) / current_price)

            content = template['content'].copy()
            for key, value in content.items():
                if isinstance(value, str):
                    content[key] = value.format(
                        etf_code=signal.etf.etf_code,
                        etf_name=signal.etf.etf_name,
                        current_weight=signal.current_weight,
                        target_weight=signal.target_weight,
                        deviation=abs(signal.current_weight - signal.target_weight),
                        action_type='买入' if signal.action_type == 'buy' else '卖出',
                        adjustment_amount=abs(signal.adjustment_amount),
                        shares=shares,
                        current_price=current_price
                    )
                elif isinstance(value, list):
                    for item in value:
                        for k, v in item.items():
                            if isinstance(v, str):
                                item[k] = v.format(
                                    etf_code=signal.etf.etf_code,
                                    action_type='BUY' if signal.action_type == 'buy' else 'SELL',
                                    shares=shares,
                                    adjustment_amount=abs(signal.adjustment_amount),
                                    current_price=current_price
                                )

            # 创建消息记录
            message = MessageRecord(
                message_id=message_id,
                template_code='REBALANCE_THRESHOLD',
                portfolio_id=signal.portfolio_id,
                trigger_type='THRESHOLD',
                trigger_data={
                    'deviations': deviations,
                    'total_value': total_value,
                    'signal_id': signal_id
                },
                title=title,
                content=content,
                priority=template['priority'],
                status='PENDING',
                scheduled_time=scheduled_time,
                expires_at=scheduled_time + timedelta(days=2)
            )

            db.session.add(message)
            db.session.commit()

            # 关联再平衡信号
            signal.message_id = message_id
            signal.notification_status = 'PENDING'
            db.session.commit()

            logger.info(f"再平衡消息创建成功: {message_id}")
            return message

        except Exception as e:
            logger.error(f"创建再平衡消息失败: {e}")
            db.session.rollback()
            return None

    def create_risk_alert_message(self, risk_monitor_id, risk_data):
        """创建风控警报 - 实时推送"""
        try:
            # 生成消息ID
            message_id = f"RISK_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{risk_monitor_id}"

            # 获取风控事件
            risk_event = RiskMonitor.query.get(risk_monitor_id)
            if not risk_event:
                logger.error(f"风控事件不存在: {risk_monitor_id}")
                return None

            # 渲染消息内容
            template = self.message_templates['RISK_DRAWDOWN']
            title = template['title'].format(
                drawdown=risk_data.get('drawdown', 0)
            )
            
            content = template['content'].copy()
            for key, value in content.items():
                if isinstance(value, str):
                    content[key] = value.format(
                        risk_level=risk_event.alert_level.upper(),
                        drawdown=risk_data.get('drawdown', 0),
                        peak_value=risk_data.get('peak_value', 0),
                        current_value=risk_data.get('current_value', 0)
                    )
                elif isinstance(value, dict):
                    for k, v in value.items():
                        if isinstance(v, str):
                            content[key][k] = v.format(
                                risk_level=risk_event.alert_level.upper(),
                                drawdown=risk_data.get('drawdown', 0),
                                peak_value=risk_data.get('peak_value', 0),
                                current_value=risk_data.get('current_value', 0)
                            )

            # 创建紧急消息
            message = MessageRecord(
                message_id=message_id,
                template_code='RISK_DRAWDOWN',
                portfolio_id=risk_event.portfolio_id,
                trigger_type='RISK',
                trigger_data=risk_data,
                title=title,
                content=content,
                priority=template['priority'],
                status='PENDING',
                scheduled_time=datetime.now(),  # 立即发送
                expires_at=datetime.now() + timedelta(hours=24)
            )

            db.session.add(message)
            db.session.commit()

            # 关联风控事件
            risk_event.message_id = message_id
            risk_event.alert_sent = True
            risk_event.alert_sent_time = datetime.now()
            db.session.commit()

            logger.warning(f"风控警报消息创建成功: {message_id} - {risk_event.alert_level}")
            return message

        except Exception as e:
            logger.error(f"创建风控警报消息失败: {e}")
            db.session.rollback()
            return None

    def _calculate_market_open_time(self):
        """计算市场开盘时间（次日9:15）"""
        now = datetime.now()
        next_day = now + timedelta(days=1)
        # 设置为次日9:15
        market_open = next_day.replace(hour=9, minute=15, second=0, microsecond=0)
        return market_open

    def get_message_status(self, message_id):
        """获取消息状态"""
        message = MessageRecord.query.filter_by(message_id=message_id).first()
        return message.status if message else None

    def update_message_status(self, message_id, status):
        """更新消息状态"""
        message = MessageRecord.query.filter_by(message_id=message_id).first()
        if message:
            message.status = status
            if status == 'SENT':
                message.sent_time = datetime.now()
            elif status == 'READ':
                message.read_time = datetime.now()
                message.read_count += 1
            db.session.commit()
            return True
        return False

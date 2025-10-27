# app/models/portfolio.py
# from app import db  # TODO: 需要修复
from datetime import datetime

class RebalanceSignal(db.Model):
    __tablename__ = 'rebalance_signals'
    
    id = db.Column(db.Integer, primary_key=True)
    portfolio_id = db.Column(db.Integer, db.ForeignKey('strategic_portfolios.id'), nullable=False)
    etf_id = db.Column(db.Integer, db.ForeignKey('strategic_etfs.id'), nullable=False)
    signal_type = db.Column(db.Enum('threshold', 'annual', 'risk_control'), nullable=False)
    trigger_reason = db.Column(db.Text, nullable=False)
    current_weight = db.Column(db.Numeric(5,4), nullable=False)
    target_weight = db.Column(db.Numeric(5,4), nullable=False)
    action_type = db.Column(db.Enum('buy', 'sell'), nullable=False)
    adjustment_amount = db.Column(db.Numeric(12,2), nullable=False)
    status = db.Column(db.Enum('pending', 'executed', 'cancelled'), default='pending')
    generated_at = db.Column(db.TIMESTAMP, server_default=db.func.current_timestamp())
    executed_at = db.Column(db.TIMESTAMP)
    message_id = db.Column(db.String(64), db.ForeignKey('message_records.message_id'))
    notification_status = db.Column(db.Enum('PENDING', 'SENT', 'CONFIRMED'), default='PENDING')
    sent_time = db.Column(db.DateTime)
    deviation_percent = db.Column(db.Numeric(8,4))
    priority = db.Column(db.Enum('LOW', 'MEDIUM', 'HIGH'), default='MEDIUM')
    expire_time = db.Column(db.DateTime)
    remarks = db.Column(db.Text)
    version = db.Column(db.Integer, default=1)
    
    # 关系
    portfolio = db.relationship('StrategicPortfolio', backref=db.backref('rebalance_signals', lazy=True))
    etf = db.relationship('StrategicETF', backref=db.backref('rebalance_signals', lazy=True))
    message = db.relationship('MessageRecord', backref=db.backref('rebalance_signals', lazy=True))

class RiskMonitor(db.Model):
    __tablename__ = 'risk_monitors'
    
    id = db.Column(db.Integer, primary_key=True)
    portfolio_id = db.Column(db.Integer, db.ForeignKey('strategic_portfolios.id'), nullable=False)
    monitor_type = db.Column(db.Enum('drawdown', 'bubble', 'liquidity', 'fundamental'), nullable=False)
    current_value = db.Column(db.Numeric(15,4))
    threshold_value = db.Column(db.Numeric(15,4))
    alert_level = db.Column(db.Enum('yellow', 'orange', 'red'), nullable=False)
    suggested_action = db.Column(db.Text, nullable=False)
    status = db.Column(db.Enum('active', 'triggered', 'resolved'), default='active')
    triggered_at = db.Column(db.TIMESTAMP)
    resolved_at = db.Column(db.TIMESTAMP)
    created_at = db.Column(db.TIMESTAMP, server_default=db.func.current_timestamp())
    rule_code = db.Column(db.String(50), db.ForeignKey('risk_rules.rule_code'))
    triggered_conditions = db.Column(db.JSON)
    recommended_actions = db.Column(db.JSON)
    message_id = db.Column(db.String(64), db.ForeignKey('message_records.message_id'))
    alert_sent = db.Column(db.Boolean, default=False)
    alert_sent_time = db.Column(db.DateTime)
    version = db.Column(db.Integer, default=1)
    
    # 关系
    portfolio = db.relationship('StrategicPortfolio', backref=db.backref('risk_monitors', lazy=True))
    rule = db.relationship('RiskRule', backref=db.backref('risk_monitors', lazy=True))
    message = db.relationship('MessageRecord', backref=db.backref('risk_monitors', lazy=True))

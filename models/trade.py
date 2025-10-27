# app/models/trade.py
# from app import db  # TODO: 需要修复
from datetime import datetime

class TradeOrder(db.Model):
    __tablename__ = 'trade_orders'
    
    id = db.Column(db.BigInteger, primary_key=True)
    order_id = db.Column(db.String(64), unique=True, nullable=False)
    message_id = db.Column(db.String(64), db.ForeignKey('message_records.message_id'), nullable=False)
    portfolio_id = db.Column(db.Integer, nullable=False)
    order_type = db.Column(db.Enum('REBALANCE', 'RISK', 'MANUAL'), nullable=False)
    status = db.Column(db.Enum('PENDING', 'CONFIRMED', 'EXECUTING', 'COMPLETED', 'CANCELLED', 'FAILED'), default='PENDING')
    instructions = db.Column(db.JSON, nullable=False)
    total_amount = db.Column(db.Numeric(12,2), nullable=False)
    filled_amount = db.Column(db.Numeric(12,2), default=0.00)
    total_quantity = db.Column(db.Integer)
    avg_price = db.Column(db.Numeric(10,4))
    confirmed_by = db.Column(db.Integer)
    confirmed_at = db.Column(db.DateTime)
    executed_at = db.Column(db.DateTime)
    validity_period = db.Column(db.DateTime)
    version = db.Column(db.Integer, default=1)
    created_at = db.Column(db.TIMESTAMP, server_default=db.func.current_timestamp())
    
    # 关系
    message = db.relationship('MessageRecord', backref=db.backref('trade_orders', lazy=True))
    
    def to_dict(self):
        return {
            'id': self.id,
            'order_id': self.order_id,
            'message_id': self.message_id,
            'portfolio_id': self.portfolio_id,
            'order_type': self.order_type,
            'status': self.status,
            'instructions': self.instructions,
            'total_amount': float(self.total_amount) if self.total_amount else 0,
            'filled_amount': float(self.filled_amount) if self.filled_amount else 0,
            'total_quantity': self.total_quantity,
            'avg_price': float(self.avg_price) if self.avg_price else None,
            'confirmed_by': self.confirmed_by,
            'confirmed_at': self.confirmed_at.isoformat() if self.confirmed_at else None,
            'executed_at': self.executed_at.isoformat() if self.executed_at else None,
            'validity_period': self.validity_period.isoformat() if self.validity_period else None,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

# app/models/message.py
# from app import db  # TODO: 需要修复
from datetime import datetime

class MessageRecord(db.Model):
    __tablename__ = 'message_records'
    
    id = db.Column(db.BigInteger, primary_key=True)
    message_id = db.Column(db.String(64), unique=True, nullable=False)
    template_code = db.Column(db.String(50), db.ForeignKey('message_templates.template_code'), nullable=False)
    portfolio_id = db.Column(db.Integer, nullable=False)
    trigger_type = db.Column(db.Enum('THRESHOLD', 'ANNUAL', 'RISK', 'SYSTEM'), nullable=False)
    trigger_data = db.Column(db.JSON, nullable=False)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.JSON, nullable=False)
    priority = db.Column(db.Enum('LOW', 'MEDIUM', 'HIGH', 'URGENT'), nullable=False)
    status = db.Column(db.Enum('PENDING', 'SENT', 'FAILED', 'READ', 'CONFIRMED'), default='PENDING')
    scheduled_time = db.Column(db.DateTime, nullable=False)
    sent_time = db.Column(db.DateTime)
    read_time = db.Column(db.DateTime)
    expires_at = db.Column(db.DateTime)
    read_count = db.Column(db.Integer, default=0)
    response_time = db.Column(db.Integer)  # 响应时间（秒）
    version = db.Column(db.Integer, default=1)
    created_at = db.Column(db.TIMESTAMP, server_default=db.func.current_timestamp())
    
    # 关系
    template = db.relationship('MessageTemplate', backref=db.backref('messages', lazy=True))
    
    def to_dict(self):
        return {
            'id': self.id,
            'message_id': self.message_id,
            'template_code': self.template_code,
            'portfolio_id': self.portfolio_id,
            'trigger_type': self.trigger_type,
            'trigger_data': self.trigger_data,
            'title': self.title,
            'content': self.content,
            'priority': self.priority,
            'status': self.status,
            'scheduled_time': self.scheduled_time.isoformat() if self.scheduled_time else None,
            'sent_time': self.sent_time.isoformat() if self.sent_time else None,
            'read_time': self.read_time.isoformat() if self.read_time else None,
            'expires_at': self.expires_at.isoformat() if self.expires_at else None,
            'read_count': self.read_count,
            'response_time': self.response_time,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

class MessageTemplate(db.Model):
    __tablename__ = 'message_templates'
    
    id = db.Column(db.Integer, primary_key=True)
    template_code = db.Column(db.String(50), unique=True, nullable=False)
    template_name = db.Column(db.String(100), nullable=False)
    message_type = db.Column(db.Enum('REBALANCE', 'RISK', 'SYSTEM'), nullable=False)
    priority = db.Column(db.Enum('LOW', 'MEDIUM', 'HIGH', 'URGENT'), default='MEDIUM')
    title_template = db.Column(db.Text, nullable=False)
    content_template = db.Column(db.JSON, nullable=False)
    channels = db.Column(db.JSON, nullable=False)  # 推送渠道配置
    is_active = db.Column(db.Boolean, default=True)
    version = db.Column(db.Integer, default=1)
    created_at = db.Column(db.TIMESTAMP, server_default=db.func.current_timestamp())
    
    def to_dict(self):
        return {
            'id': self.id,
            'template_code': self.template_code,
            'template_name': self.template_name,
            'message_type': self.message_type,
            'priority': self.priority,
            'title_template': self.title_template,
            'content_template': self.content_template,
            'channels': self.channels,
            'is_active': self.is_active,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

# app/routes/__init__.py
from .api.messages import messages_bp

def register_blueprints(app):
    """注册所有蓝图"""
    app.register_blueprint(messages_bp, url_prefix='/api')

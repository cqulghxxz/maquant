"""
开发环境配置
"""

from . import DevelopmentConfig


class DevelopmentConfig(DevelopmentConfig):
    """开发环境特定配置"""
    
    # 开发环境特定配置
    SERVER_NAME = 'localhost:5000'
    PREFERRED_URL_SCHEME = 'http'

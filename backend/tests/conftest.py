"""
pytest配置
"""

import pytest
import sys
import os

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from main import create_app


@pytest.fixture
def app():
    """创建测试应用"""
    app = create_app('testing')
    app.config['TESTING'] = True
    app.config['WTF_CSRF_ENABLED'] = False
    
    yield app


@pytest.fixture
def client(app):
    """创建测试客户端"""
    return app.test_client()


@pytest.fixture
def runner(app):
    """创建CLI运行器"""
    return app.test_cli_runner()


@pytest.fixture
def db_session(app):
    """创建数据库会话"""
    from services.database import get_db_session
    
    with app.app_context():
        session = get_db_session()
        
        # 创建测试数据库表
        from models import Base
        Base.metadata.create_all(bind=session.get_bind())
        
        yield session
        
        # 清理测试数据
        session.rollback()
        session.close()

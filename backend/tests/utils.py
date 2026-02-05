"""
测试工具模块
"""

import json
from typing import Dict, Any


def create_test_user(client, username='testuser', password='testpass'):
    """创建测试用户"""
    user_data = {
        'username': username,
        'password': password,
        'email': f'{username}@test.com'
    }
    
    response = client.post('/api/auth/register', 
                          data=json.dumps(user_data),
                          content_type='application/json')
    
    return response


def login_test_user(client, username='testuser', password='testpass'):
    """登录测试用户"""
    login_data = {
        'username': username,
        'password': password
    }
    
    response = client.post('/api/auth/login', 
                          data=json.dumps(login_data),
                          content_type='application/json')
    
    return response


def assert_response_success(response, status_code=200):
    """断言响应成功"""
    assert response.status_code == status_code
    data = response.get_json()
    assert data.get('success') is True
    return data


def assert_response_error(response, status_code=400):
    """断言响应错误"""
    assert response.status_code == status_code
    data = response.get_json()
    assert data.get('success') is False
    return data

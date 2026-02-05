#!/usr/bin/env python3
"""
测试新的项目结构是否正常工作
"""

import sys
import os

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_config_import():
    """测试配置模块导入"""
    try:
        from config import get_config, Config, DevelopmentConfig
        print("✅ 配置模块导入成功")
        
        # 测试配置获取
        config = get_config('development')
        print(f"✅ 开发环境配置获取成功: {config.DEBUG}")
        
        return True
    except Exception as e:
        print(f"❌ 配置模块导入失败: {e}")
        return False

def test_routes_import():
    """测试路由模块导入"""
    try:
        from app.routes import register_routes
        print("✅ 路由注册器导入成功")
        
        # 测试路由模块导入（跳过数据库依赖的模块）
        from app.routes import main
        print("✅ 主路由模块导入成功")
        
        return True
    except Exception as e:
        print(f"❌ 路由模块导入失败: {e}")
        return False

def test_app_factory():
    """测试应用工厂"""
    try:
        from core.app_factory import create_app
        
        # 创建测试应用
        app = create_app('testing')
        print("✅ 应用工厂创建成功")
        
        # 测试配置
        assert app.config['TESTING'] == True
        print("✅ 测试配置正确")
        
        return True
    except Exception as e:
        print(f"❌ 应用工厂测试失败: {e}")
        return False

def main():
    """主测试函数"""
    print("🧪 开始测试新的项目结构...")
    print("=" * 50)
    
    tests = [
        ("配置模块", test_config_import),
        ("路由模块", test_routes_import),
        ("应用工厂", test_app_factory)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n🔍 测试: {test_name}")
        if test_func():
            passed += 1
    
    print("\n" + "=" * 50)
    print(f"📊 测试结果: {passed}/{total} 通过")
    
    if passed == total:
        print("🎉 项目结构优化成功！")
        print("📋 优化内容：")
        print("  ✅ 统一路由组织结构")
        print("  ✅ 完善配置管理")
        print("  ✅ 改进测试框架")
        print("  ✅ 创建结构文档")
    else:
        print("⚠️  部分测试失败，需要进一步调试")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
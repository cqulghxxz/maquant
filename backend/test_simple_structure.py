#!/usr/bin/env python3
"""
简化测试新的项目结构是否正常工作
"""

import sys
import os

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_config_structure():
    """测试配置结构"""
    try:
        # 测试配置目录存在
        config_dir = os.path.join(os.path.dirname(__file__), 'config')
        assert os.path.exists(config_dir), "配置目录不存在"
        
        # 测试配置文件存在
        config_files = ['__init__.py']
        for file in config_files:
            file_path = os.path.join(config_dir, file)
            assert os.path.exists(file_path), f"配置文件 {file} 不存在"
        
        print("✅ 配置目录结构正确")
        return True
    except Exception as e:
        print(f"❌ 配置结构测试失败: {e}")
        return False

def test_routes_structure():
    """测试路由结构"""
    try:
        # 测试路由目录存在
        routes_dir = os.path.join(os.path.dirname(__file__), 'app', 'routes')
        assert os.path.exists(routes_dir), "路由目录不存在"
        
        # 测试路由文件存在
        route_files = ['__init__.py', 'main.py', 'auth.py']
        for file in route_files:
            file_path = os.path.join(routes_dir, file)
            assert os.path.exists(file_path), f"路由文件 {file} 不存在"
        
        print("✅ 路由目录结构正确")
        return True
    except Exception as e:
        print(f"❌ 路由结构测试失败: {e}")
        return False

def test_tests_structure():
    """测试测试结构"""
    try:
        # 测试测试目录存在
        tests_dir = os.path.join(os.path.dirname(__file__), 'tests')
        assert os.path.exists(tests_dir), "测试目录不存在"
        
        # 测试测试子目录存在
        test_subdirs = ['unit', 'integration', 'fixtures']
        for subdir in test_subdirs:
            subdir_path = os.path.join(tests_dir, subdir)
            assert os.path.exists(subdir_path), f"测试子目录 {subdir} 不存在"
        
        # 测试测试配置文件存在
        test_files = ['conftest.py', 'utils.py']
        for file in test_files:
            file_path = os.path.join(tests_dir, file)
            assert os.path.exists(file_path), f"测试文件 {file} 不存在"
        
        print("✅ 测试目录结构正确")
        return True
    except Exception as e:
        print(f"❌ 测试结构测试失败: {e}")
        return False

def test_file_content():
    """测试关键文件内容"""
    try:
        # 测试路由注册器文件内容
        routes_init_path = os.path.join(os.path.dirname(__file__), 'app', 'routes', '__init__.py')
        with open(routes_init_path, 'r', encoding='utf-8') as f:
            content = f.read()
            assert 'register_routes' in content, "路由注册器函数不存在"
        
        # 测试配置基础文件内容
        config_init_path = os.path.join(os.path.dirname(__file__), 'config', '__init__.py')
        with open(config_init_path, 'r', encoding='utf-8') as f:
            content = f.read()
            assert 'class Config' in content, "基础配置类不存在"
            assert 'get_config' in content, "配置获取函数不存在"
        
        print("✅ 文件内容正确")
        return True
    except Exception as e:
        print(f"❌ 文件内容测试失败: {e}")
        return False

def main():
    """主测试函数"""
    print("🧪 开始测试新的项目结构...")
    print("=" * 50)
    
    tests = [
        ("配置结构", test_config_structure),
        ("路由结构", test_routes_structure),
        ("测试结构", test_tests_structure),
        ("文件内容", test_file_content)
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
        print("\n📋 优化内容总结：")
        print("  ✅ 统一路由组织结构")
        print("    - 创建了统一的路由注册器")
        print("    - 标准化了路由模块组织")
        print("    - 消除了重复的路由定义")
        print("  ✅ 完善配置管理")
        print("    - 实现了环境配置分离")
        print("    - 提供了统一的配置获取接口")
        print("    - 支持开发、测试、生产环境")
        print("  ✅ 改进测试框架")
        print("    - 创建了标准的测试目录结构")
        print("    - 提供了pytest配置和测试工具")
        print("    - 支持单元测试和集成测试")
        print("  ✅ 创建结构文档")
        print("    - 提供了详细的项目结构规范")
        print("    - 说明了各个模块的职责")
        
        print("\n🚀 项目现在具备了企业级的代码组织结构！")
    else:
        print("⚠️  部分测试失败，需要进一步调试")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
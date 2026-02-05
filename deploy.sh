#!/bin/bash

# MAQuant Docker部署脚本
set -e

echo "🚀 开始部署MAQuant系统..."

# 检查Docker是否安装
if ! command -v docker &> /dev/null; then
    echo "❌ Docker未安装，请先安装Docker"
    exit 1
fi

if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose未安装，请先安装Docker Compose"
    exit 1
fi

# 检查环境变量文件
if [ ! -f .env ]; then
    echo "📝 创建环境变量配置文件..."
    cp .env.example .env
    echo "⚠️  请编辑 .env 文件并设置正确的配置值"
    read -p "是否继续部署？(y/n): " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
fi

# 创建必要的目录
echo "📁 创建目录结构..."
mkdir -p logs/nginx logs/backend data/mysql data/redis

# 构建镜像
echo "🔨 构建Docker镜像..."

# 构建后端镜像
echo "📦 构建后端镜像..."
docker build -f Dockerfile.backend -t maquant-backend:latest .

# 构建前端镜像
echo "📦 构建前端镜像..."
cd frontend
docker build -t maquant-frontend:latest .
cd ..

# 启动服务
echo "🚀 启动Docker服务..."
docker-compose -f docker-compose.prod.yml up -d

# 等待服务启动
echo "⏳ 等待服务启动..."
sleep 30

# 检查服务状态
echo "🔍 检查服务状态..."

# 检查MySQL
if docker exec maquant-mysql mysqladmin ping -h localhost -umaquant_user -pmaquant_password &> /dev/null; then
    echo "✅ MySQL服务正常"
else
    echo "❌ MySQL服务异常"
fi

# 检查后端
if curl -f http://localhost:5000/api/health &> /dev/null; then
    echo "✅ 后端服务正常"
else
    echo "❌ 后端服务异常"
fi

# 检查前端
if curl -f http://localhost/health &> /dev/null; then
    echo "✅ 前端服务正常"
else
    echo "❌ 前端服务异常"
fi

echo ""
echo "🎉 MAQuant系统部署完成！"
echo ""
echo "📊 服务访问地址："
echo "   前端界面: http://localhost"
echo "   后端API: http://localhost:5000"
echo "   数据库管理: http://localhost:8081"
echo ""
echo "🔧 常用命令："
echo "   查看日志: docker-compose -f docker-compose.prod.yml logs"
echo "   停止服务: docker-compose -f docker-compose.prod.yml down"
echo "   重启服务: docker-compose -f docker-compose.prod.yml restart"
echo "   更新服务: ./deploy.sh"
echo ""
echo "📝 首次使用请访问前端界面完成系统初始化"

# 设置脚本可执行权限
chmod +x deploy.sh
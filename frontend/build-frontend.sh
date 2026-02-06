#!/bin/bash

# 前端Docker镜像构建脚本
# 使用国内镜像源加速构建

echo "🚀 开始构建前端Docker镜像..."

# 检查Docker是否运行
if ! docker info > /dev/null 2>&1; then
    echo "❌ Docker未运行，请启动Docker服务"
    exit 1
fi

# 设置Docker镜像加速器（使用国内镜像源）
echo "📦 配置Docker镜像加速器..."

# 使用阿里云镜像加速器
export DOCKER_BUILDKIT=1
export BUILDKIT_PROGRESS=plain

# 构建前端镜像（使用国内镜像源）
echo "🔨 构建前端Docker镜像..."
docker build \
    --progress=plain \
    --build-arg BUILDKIT_INLINE_CACHE=1 \
    -t maquant-frontend:latest \
    -t maquant-frontend:1.0.0 \
    .

if [ $? -eq 0 ]; then
    echo "✅ 前端Docker镜像构建成功！"
    
    # 显示镜像信息
    echo ""
    echo "📊 镜像信息:"
    docker images | grep maquant-frontend
    
    echo ""
    echo "🚀 镜像构建完成，可以用于部署:"
    echo "   docker run -d -p 80:80 maquant-frontend:latest"
    echo ""
    echo "💡 或者使用docker-compose启动完整服务:"
    echo "   docker-compose up -d"
else
    echo "❌ 前端Docker镜像构建失败"
    exit 1
fi
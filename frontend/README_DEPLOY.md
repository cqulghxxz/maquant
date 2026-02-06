# MAQuant前端部署指南

## 🚀 前端Docker镜像构建完成

### 📦 已创建的镜像
- **`maquant-frontend:latest`** - 标准版本（需要后端服务）
- **`maquant-frontend:standalone`** - 独立运行版本（已测试成功）

### 🔧 部署方式

#### 1. 独立运行（推荐测试）
```bash
# 启动独立前端容器
docker run -d --name maquant-frontend -p 80:80 maquant-frontend:standalone

# 访问前端
curl http://localhost:80
```

#### 2. 完整服务部署
```bash
# 启动完整服务（后端+前端+数据库）
docker-compose up -d

# 或只启动前端
docker-compose up -d frontend
```

#### 3. 生产环境部署
```bash
# 生产环境配置
FLASK_ENV=production docker-compose up -d
```

### 📊 镜像信息
```bash
# 查看已构建的镜像
docker images | grep maquant-frontend

# 输出示例：
# maquant-frontend:standalone   103MB
# maquant-frontend:latest       103MB
```

### 🧪 健康检查
前端服务包含健康检查端点：
- **独立模式**: `http://localhost/health`
- **完整模式**: `http://localhost/health`

### 🔄 构建和更新

#### 重新构建镜像
```bash
cd frontend

# 构建标准版本
docker build -t maquant-frontend:latest .

# 构建独立版本
docker build -f Dockerfile.standalone -t maquant-frontend:standalone .
```

#### 推送镜像到仓库（可选）
```bash
docker tag maquant-frontend:latest your-registry/maquant-frontend:latest
docker push your-registry/maquant-frontend:latest
```

### 🎯 部署验证

#### 1. 检查容器状态
```bash
docker ps | grep maquant-frontend
```

#### 2. 查看容器日志
```bash
docker logs maquant-frontend
```

#### 3. 健康检查
```bash
curl http://localhost/health
```

#### 4. 访问前端界面
```bash
# 在浏览器中访问
http://localhost
```

### 💡 注意事项

1. **独立模式**：API功能受限，显示提示信息
2. **完整模式**：需要后端服务支持API功能
3. **端口冲突**：确保80端口未被占用
4. **资源限制**：生产环境建议调整资源限制

### 🚀 快速开始

```bash
# 1. 启动独立前端（最快）
docker run -d --name maquant-frontend -p 80:80 maquant-frontend:standalone

# 2. 访问前端
open http://localhost

# 3. 检查状态
curl http://localhost/health
```

前端Docker镜像已准备就绪，可以立即部署使用！
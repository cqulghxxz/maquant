# 前端开发环境Dockerfile - Vue 3 + TypeScript（带热加载）
FROM node:18-alpine

# 设置时区
RUN apk add --no-cache tzdata
ENV TZ=Asia/Shanghai

# 设置工作目录
WORKDIR /app

# 复制package文件（利用Docker缓存层）
COPY package*.json ./

# 安装依赖（生产+开发）
RUN npm install

# 复制源代码
COPY . .

# 暴露Vue开发服务器端口
EXPOSE 5173

# 设置环境变量（解决Docker热重载问题）
ENV CHOKIDAR_USEPOLLING=true
ENV WATCHPACK_POLLING=true
ENV HMR=true

# 启动开发服务器
CMD ["npm", "run", "dev", "--", "--host", "0.0.0.0"]
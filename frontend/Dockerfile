FROM node:18-alpine

# 设置时区
RUN apk add --no-cache tzdata
ENV TZ=Asia/Shanghai

# 设置工作目录
WORKDIR /app

# 设置 npm 国内镜像源（淘宝源）
RUN npm config set registry https://registry.npmmirror.com

# 复制package文件
COPY package*.json ./

# 安装依赖（使用国内源）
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

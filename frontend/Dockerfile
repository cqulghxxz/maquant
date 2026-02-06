# 前端Dockerfile - Vue 3 + TypeScript
# 简化版本：使用预构建的静态文件
FROM nginx:1.28.0-alpine

# 设置时区
RUN apk add --no-cache tzdata
ENV TZ=Asia/Shanghai

# 创建静态文件目录
RUN mkdir -p /usr/share/nginx/html

# 复制预构建的静态文件（如果存在）
# 如果没有dist目录，将创建一个简单的占位页面
COPY index.html /usr/share/nginx/html/

# 复制nginx配置
COPY nginx.conf /etc/nginx/nginx.conf

# 暴露端口
EXPOSE 80

# 启动nginx
CMD ["nginx", "-g", "daemon off;"]
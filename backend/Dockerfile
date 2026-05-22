FROM python:3.10-slim

# 替换 apt 源为清华源（加速系统包下载）
RUN sed -i 's/deb.debian.org/mirrors.tuna.tsinghua.edu.cn/g' /etc/apt/sources.list.d/debian.sources 2>/dev/null || \
    sed -i 's|http://deb.debian.org|http://mirrors.tuna.tsinghua.edu.cn|g' /etc/apt/sources.list

WORKDIR /app

# 设置时区和环境变量
ENV TZ=Asia/Shanghai \
    PYTHONUNBUFFERED=1 \
    DEBIAN_FRONTEND=noninteractive

# 安装系统依赖（tzdata 时区，gcc/g++ 编译某些包）
RUN apt-get update && apt-get install -y \
    tzdata \
    gcc \
    g++ \
    && ln -snf /usr/share/zoneinfo/$TZ /etc/localtime \
    && echo $TZ > /etc/timezone \
    && rm -rf /var/lib/apt/lists/* \
    && apt-get clean

# 配置 pip 使用清华源
RUN pip config set global.index-url https://pypi.tuna.tsinghua.edu.cn/simple

# 复制并安装 Python 依赖
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 复制应用代码
COPY . .

# 验证 Flask 安装
RUN python -c "import flask; print('✓ Flask installed successfully')"

# 暴露端口
EXPOSE 5000

# 启动命令
CMD ["python", "main.py"]

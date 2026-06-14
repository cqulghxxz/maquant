# ============================================================
# MAQuant · 单容器全合一镜像
# 栈：Debian 12 (bookworm-slim) + MariaDB + Python 3.11 + Node 20
# 进程：supervisord 管理 mysqld + flask
# 端口：8080 → 前端页面 + /api/* （Flask 同时托管静态与 API）
# ============================================================

FROM debian:bookworm-slim

# ---------- 环境变量 ----------
ENV DEBIAN_FRONTEND=noninteractive \
    TZ=Asia/Shanghai \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    NODE_MAJOR=20 \
    APP_HOME=/app

WORKDIR ${APP_HOME}

# ---------- 基础系统包 ----------
RUN apt-get update \
 && apt-get install -y --no-install-recommends \
        curl ca-certificates gnupg lsb-release \
        mariadb-server mariadb-client \
        python3 python3-pip python3-venv \
        supervisor tzdata git \
        build-essential pkg-config libmariadb-dev \
        default-libmysqlclient-dev \
 && ln -sf /usr/share/zoneinfo/${TZ} /etc/localtime \
 && echo ${TZ} > /etc/timezone \
 && rm -rf /var/lib/apt/lists/*

# ---------- Node.js（官方源，避免 Debian 自带的老版本） ----------
RUN curl -fsSL https://deb.nodesource.com/setup_${NODE_MAJOR}.x | bash - \
 && apt-get install -y --no-install-recommends nodejs \
 && rm -rf /var/lib/apt/lists/* \
 && npm config set registry https://registry.npmmirror.com \
 && npm cache clean --force

# ---------- 准备数据目录 ----------
RUN mkdir -p /var/run/mysqld /var/lib/mysql /var/log/mysql \
 && chown -R mysql:mysql /var/run/mysqld /var/lib/mysql /var/log/mysql

# ---------- 复制项目代码 ----------
COPY backend  ${APP_HOME}/backend
COPY frontend ${APP_HOME}/frontend
COPY db       ${APP_HOME}/db

# ---------- Python 依赖 ----------
RUN python3 -m venv /opt/venv \
 && /opt/venv/bin/pip install --no-cache-dir --upgrade pip \
 && /opt/venv/bin/pip install --no-cache-dir -r ${APP_HOME}/backend/requirements.txt \
    --index-url https://pypi.tuna.tsinghua.edu.cn/simple

# ---------- 构建前端 ----------
RUN cd ${APP_HOME}/frontend \
 && npm install --no-audit --no-fund --loglevel=error \
 && npm run build \
 && rm -rf node_modules

# ---------- 把前端构建产物软链到 backend/static，让 Flask 托管 ----------
RUN ln -sfn ${APP_HOME}/frontend/dist ${APP_HOME}/backend/static

# ---------- 复制入口脚本 + supervisord 配置（在下面生成） ----------
COPY docker/entrypoint.sh    /entrypoint.sh
COPY docker/supervisord.conf /etc/supervisor/conf.d/supervisord.conf

RUN chmod +x /entrypoint.sh

# ---------- 暴露一个端口：Flask 同时服务页面 + API ----------
EXPOSE 8080

# ---------- 健康检查 ----------
HEALTHCHECK --interval=30s --timeout=5s --retries=3 \
  CMD curl -fsS http://127.0.0.1:8080/api/health || exit 1

ENTRYPOINT ["/entrypoint.sh"]
CMD ["supervisord", "-c", "/etc/supervisor/conf.d/supervisord.conf"]

#!/bin/bash
# ============================================================
# MAQuant 单容器入口脚本
# 负责：
#   1) 首次运行时初始化 MariaDB 数据目录 + 用户 + 库
#   2) 执行 db/init/*.sql 初始化业务库
#   3) 启动 supervisord 接管 mysqld + flask
# ============================================================

set -euo pipefail

MYSQL_DATABASE="${MYSQL_DATABASE:-maquant}"
MYSQL_USER="${MYSQL_USER:-maquant}"
MYSQL_PASSWORD="${MYSQL_PASSWORD:-maquant123}"
MYSQL_ROOT_PASSWORD="${MYSQL_ROOT_PASSWORD:-rootpass}"

log() { echo "[entrypoint] $*"; }

# ---- 1. 首次运行：初始化 MariaDB 数据目录 ----
if [ ! -f /var/lib/mysql/ibdata1 ]; then
    log "首次启动 → 初始化 MariaDB 数据目录"
    mysql_install_db --user=mysql --datadir=/var/lib/mysql > /dev/null

    # 启动临时 mysqld
    log "启动临时 mysqld 以初始化用户与数据库"
    mariadbd --user=mysql --datadir=/var/lib/mysql --skip-networking &
    PID="$!"

    # 等它就绪
    for i in $(seq 1 30); do
        if mysql -u root -e "SELECT 1" >/dev/null 2>&1; then break; fi
        sleep 1
    done

    # 创建 root + 业务用户 + 业务库
    log "创建 root / 用户 / 数据库"
    mysql -u root <<-EOSQL
        SET @@SESSION.SQL_LOG_BIN=0;
        DELETE FROM mysql.user WHERE user NOT IN ('mysql.sys', 'mariadb.sys');
        FLUSH PRIVILEGES;
        CREATE USER IF NOT EXISTS 'root'@'%' IDENTIFIED BY '${MYSQL_ROOT_PASSWORD}';
        GRANT ALL PRIVILEGES ON *.* TO 'root'@'%' WITH GRANT OPTION;
        CREATE DATABASE IF NOT EXISTS ${MYSQL_DATABASE} CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
        CREATE USER IF NOT EXISTS '${MYSQL_USER}'@'%' IDENTIFIED BY '${MYSQL_PASSWORD}';
        GRANT ALL PRIVILEGES ON ${MYSQL_DATABASE}.* TO '${MYSQL_USER}'@'%';
        FLUSH PRIVILEGES;
EOSQL

    # 执行 SQL 初始化脚本
    for f in /app/db/init/*.sql; do
        [ -f "$f" ] || continue
        log "执行初始化脚本: $(basename "$f")"
        mysql -u "${MYSQL_USER}" -p"${MYSQL_PASSWORD}" "${MYSQL_DATABASE}" < "$f" || {
            log "⚠️  脚本 $(basename "$f") 执行失败，继续"
        }
    done

    # 停掉临时 mysqld
    mysqladmin -u root shutdown 2>/dev/null || kill "$PID" 2>/dev/null || true
    wait "$PID" 2>/dev/null || true
    log "数据库初始化完成"
fi

log "启动 supervisord (mysqld + flask)"
exec "$@"

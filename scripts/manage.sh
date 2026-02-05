#!/bin/bash

# MAQuant容器管理脚本
set -e

COMPOSE_FILE="docker-compose.prod.yml"

show_help() {
    cat << EOF
MAQuant容器管理脚本

用法: $0 <命令> [选项]

命令:
    start       启动所有服务
    stop        停止所有服务
    restart     重启所有服务
    status      查看服务状态
    logs        查看服务日志
    update      更新服务（重新构建镜像）
    backup      备份数据
    restore     恢复数据
    clean       清理容器和镜像
    help        显示此帮助信息

选项:
    -f, --follow    实时跟踪日志（仅logs命令）
    -s, --service   指定服务名称（仅logs命令）

示例:
    $0 start                    # 启动所有服务
    $0 logs -f -s backend       # 实时查看后端日志
    $0 backup                   # 备份数据
    $0 update                   # 更新服务
EOF
}

start_services() {
    echo "🚀 启动MAQuant服务..."
    docker-compose -f $COMPOSE_FILE up -d
    echo "✅ 服务启动完成"
}

stop_services() {
    echo "🛑 停止MAQuant服务..."
    docker-compose -f $COMPOSE_FILE down
    echo "✅ 服务已停止"
}

restart_services() {
    echo "🔄 重启MAQuant服务..."
    docker-compose -f $COMPOSE_FILE restart
    echo "✅ 服务重启完成"
}

show_status() {
    echo "🔍 服务状态检查..."
    docker-compose -f $COMPOSE_FILE ps
    
    echo ""
    echo "📊 资源使用情况:"
    docker stats --no-stream --format "table {{.Container}}\t{{.CPUPerc}}\t{{.MemUsage}}\t{{.NetIO}}" \
        maquant-mysql maquant-backend maquant-frontend maquant-redis 2>/dev/null || echo "部分服务未运行"
}

show_logs() {
    local service=""
    local follow=""
    
    while [[ $# -gt 0 ]]; do
        case $1 in
            -f|--follow)
                follow="-f"
                shift
                ;;
            -s|--service)
                service="$2"
                shift 2
                ;;
            *)
                shift
                ;;
        esac
    done
    
    if [ -n "$service" ]; then
        docker-compose -f $COMPOSE_FILE logs $follow $service
    else
        docker-compose -f $COMPOSE_FILE logs $follow
    fi
}

update_services() {
    echo "🔄 更新MAQuant服务..."
    
    # 拉取最新代码（如果使用git）
    if [ -d ".git" ]; then
        echo "📥 拉取最新代码..."
        git pull
    fi
    
    # 重新构建镜像
    echo "🔨 重新构建镜像..."
    docker-compose -f $COMPOSE_FILE build --no-cache
    
    # 重启服务
    restart_services
    
    echo "✅ 服务更新完成"
}

backup_data() {
    echo "💾 备份MAQuant数据..."
    
    local backup_dir="backups/$(date +%Y%m%d_%H%M%S)"
    mkdir -p "$backup_dir"
    
    # 备份MySQL数据
    echo "📦 备份MySQL数据库..."
    docker exec maquant-mysql mysqldump -u maquant_user -pmaquant_password maquant > "$backup_dir/maquant.sql"
    
    # 备份Redis数据（如果启用）
    if docker ps | grep -q maquant-redis; then
        echo "📦 备份Redis数据..."
        docker exec maquant-redis redis-cli --rdb - > "$backup_dir/dump.rdb" 2>/dev/null || echo "Redis备份跳过"
    fi
    
    # 备份配置文件
    echo "📦 备份配置文件..."
    cp .env "$backup_dir/" 2>/dev/null || echo "配置文件备份跳过"
    
    # 创建压缩包
    echo "📦 创建备份压缩包..."
    tar -czf "$backup_dir.tar.gz" -C "$(dirname "$backup_dir")" "$(basename "$backup_dir")"
    rm -rf "$backup_dir"
    
    echo "✅ 数据备份完成: $backup_dir.tar.gz"
}

restore_data() {
    local backup_file="$1"
    
    if [ -z "$backup_file" ]; then
        echo "请指定备份文件路径"
        exit 1
    fi
    
    if [ ! -f "$backup_file" ]; then
        echo "备份文件不存在: $backup_file"
        exit 1
    fi
    
    echo "🔄 恢复MAQuant数据..."
    
    # 解压备份文件
    local temp_dir="$(mktemp -d)"
    tar -xzf "$backup_file" -C "$temp_dir"
    
    # 恢复MySQL数据
    if [ -f "$temp_dir/maquant.sql" ]; then
        echo "📦 恢复MySQL数据库..."
        docker exec -i maquant-mysql mysql -u maquant_user -pmaquant_password maquant < "$temp_dir/maquant.sql"
    fi
    
    # 恢复Redis数据
    if [ -f "$temp_dir/dump.rdb" ] && docker ps | grep -q maquant-redis; then
        echo "📦 恢复Redis数据..."
        docker cp "$temp_dir/dump.rdb" maquant-redis:/data/dump.rdb
        docker restart maquant-redis
    fi
    
    # 清理临时文件
    rm -rf "$temp_dir"
    
    echo "✅ 数据恢复完成"
}

clean_system() {
    echo "🧹 清理MAQuant系统..."
    
    read -p "确定要清理所有容器和镜像吗？(y/n): " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        echo "操作已取消"
        exit 0
    fi
    
    # 停止并删除容器
    docker-compose -f $COMPOSE_FILE down -v
    
    # 删除镜像
    docker rmi maquant-backend:latest maquant-frontend:latest 2>/dev/null || true
    
    # 清理无用资源
    docker system prune -f
    
    echo "✅ 系统清理完成"
}

# 主程序
case "${1:-help}" in
    start)
        start_services
        ;;
    stop)
        stop_services
        ;;
    restart)
        restart_services
        ;;
    status)
        show_status
        ;;
    logs)
        shift
        show_logs "$@"
        ;;
    update)
        update_services
        ;;
    backup)
        backup_data
        ;;
    restore)
        shift
        restore_data "$1"
        ;;
    clean)
        clean_system
        ;;
    help|--help|-h)
        show_help
        ;;
    *)
        echo "错误: 未知命令 '$1'"
        echo "使用 '$0 help' 查看帮助信息"
        exit 1
        ;;
esac
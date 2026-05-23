# MAQuant 量化投资系统

基于 Flask 的量化投资组合管理系统，支持战略资产配置、再平衡引擎、风险管理和网格交易策略。

## 项目结构

```
backend/
├── app/
│   ├── auth/              # 认证模块
│   ├── services/          # 核心业务服务
│   │   ├── config.py      # 战略配置
│   │   ├── portfolio.py   # 组合管理+价格服务
│   │   ├── rebalancing.py # 再平衡引擎
│   │   ├── risk.py       # 风险管理
│   │   ├── signal.py     # 信号引擎
│   │   └── grid.py       # 网格策略+微信推送
│   ├── routes.py         # 统一API路由
│   └── __init__.py       # 应用工厂
├── config/               # 配置文件
├── services/             # 数据库服务
├── main.py              # 应用入口
├── cli.py               # 命令行测试工具
└── docker-compose.yml   # 容器编排
```

## 核心功能

| 模块 | 功能 |
|------|------|
| 战略配置 | 6只ETF战略配置，动态容忍区间(K因子) |
| 再平衡 | 阈值/季度/年度三种再平衡模式 |
| 风险管理 | 回撤预警(15%/25%/40%)，安全阀 |
| 信号引擎 | L1-L5信号等级，微信推送 |
| 网格策略 | 季度网格(±15%, 7格)，破网机制 |

## 快速开始

```bash
# 启动服务
docker compose up -d backend

# 运行CLI测试
docker exec maquant-backend python cli.py 9

# API服务
docker exec maquant-backend python main.py
```

## API端点

| 方法 | 路径 | 描述 |
|------|------|------|
| GET | /api/health | 健康检查 |
| GET | /api/strategic-config | 战略配置 |
| GET | /api/prices | ETF价格 |
| GET | /api/rebalancing | 再平衡状态 |
| GET | /api/risk | 风险状态 |
| GET | /api/signals | 信号状态 |
| GET | /api/grid | 网格状态 |

## CLI测试菜单

```bash
docker exec maquant-backend python cli.py 1   # 战略配置
docker exec maquant-backend python cli.py 2   # 再平衡
docker exec maquant-backend python cli.py 3   # 风险管理
docker exec maquant-backend python cli.py 4   # 信号引擎
docker exec maquant-backend python cli.py 5   # 网格策略
docker exec maquant-backend python cli.py 6   # 日终监控
docker exec maquant-backend python cli.py 7   # 微信推送
docker exec maquant-backend python cli.py 8   # 价格服务
docker exec maquant-backend python cli.py 9   # 全部测试
```

## 环境变量

| 变量 | 默认值 | 描述 |
|------|--------|------|
| DB_HOST | maquant-mysql | 数据库地址 |
| DB_USER | maquant | 数据库用户 |
| DB_PASSWORD | maquant@lgh740729 | 数据库密码 |
| DB_NAME | maquant | 数据库名 |

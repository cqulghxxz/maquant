# MAQuant 量化投资系统

智能投资组合管理与风险监控系统

## 项目概览

| 模块 | 技术栈 | 描述 |
|------|--------|------|
| **Backend** | Python + Flask | 核心业务逻辑、API服务 |
| **Frontend** | Vue 3 + Element Plus | Web管理界面 |
| **Database** | MySQL | 数据存储 |
| **CLI** | Python | 命令行测试工具 |

## 目录结构

```
maquant/
├── backend/                 # 后端服务
│   ├── app/
│   │   ├── auth/           # 认证模块
│   │   ├── services/       # 核心业务服务
│   │   │   ├── config.py    # 配置管理
│   │   │   ├── portfolio.py # 组合管理
│   │   │   ├── rebalancing.py # 再平衡引擎
│   │   │   ├── risk.py     # 风险管理
│   │   │   ├── signal.py   # 信号引擎
│   │   │   └── grid.py     # 网格策略
│   │   ├── routes.py       # 统一API路由
│   │   └── __init__.py    # 应用工厂
│   ├── config/             # 配置文件
│   ├── services/           # 数据库服务
│   ├── main.py             # 入口文件
│   ├── cli.py              # CLI测试工具
│   └── README.md
├── frontend/               # 前端服务
│   ├── src/
│   │   ├── components/     # 公共组件
│   │   ├── views/          # 页面视图
│   │   ├── router/         # 路由配置
│   │   └── stores/         # 状态管理
│   ├── docker-compose.yml
│   ├── Dockerfile
│   ├── nginx.conf
│   └── README.md
├── db/                     # 数据库
│   ├── init/               # 初始化脚本
│   ├── data/               # 数据目录
│   ├── docker-compose.yml
│   └── README.md
└── docker-compose.yml       # 根容器编排
```

## 快速开始

### 1. 启动所有服务

```bash
docker-compose up -d
```

### 2. 访问服务

- 前端: http://localhost:80
- 后端API: http://localhost:5000
- 数据库: localhost:3306

### 3. CLI测试

```bash
docker exec maquant-backend python cli.py 9
```

## 功能模块

### 后端服务 (Backend)

| 服务 | 描述 |
|------|------|
| `config.py` | 战略资产配置、动态容忍区间 |
| `portfolio.py` | 价格服务、组合计算 |
| `rebalancing.py` | 再平衡引擎（阈值/季度/年度） |
| `risk.py` | 风险管理、回撤预警 |
| `signal.py` | 信号引擎（L1-L5） |
| `grid.py` | 网格策略、微信推送 |

### 前端页面 (Frontend)

| 页面 | 描述 |
|------|------|
| Dashboard | 系统总览 |
| Portfolio | 组合管理 |
| RiskView | 风险管理 |
| RebalanceView | 再平衡引擎 |
| GridView | 网格策略 |
| SignalView | 信号引擎 |
| Settings | 系统设置 |

## 技术栈

- **Backend**: Python 3, Flask, SQLAlchemy, MySQL
- **Frontend**: Vue 3, TypeScript, Element Plus, ECharts
- **Database**: MySQL 8.0
- **Container**: Docker, Docker Compose

## License

MIT

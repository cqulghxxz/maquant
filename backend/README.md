# MAQuant Backend

后端服务 - Flask REST API

## 目录结构

```
backend/
├── app/
│   ├── auth/               # 认证模块
│   │   ├── __init__.py
│   │   ├── manager.py
│   │   └── routes.py
│   ├── services/           # 核心业务服务
│   │   ├── __init__.py
│   │   ├── config.py       # 战略资产配置
│   │   ├── portfolio.py    # 组合管理+价格服务
│   │   ├── rebalancing.py  # 再平衡引擎
│   │   ├── risk.py         # 风险管理
│   │   ├── signal.py       # 信号引擎
│   │   └── grid.py         # 网格策略+微信推送
│   ├── routes.py           # 统一API路由
│   └── __init__.py        # 应用工厂
├── config/                 # 配置文件
├── services/               # 数据库服务
│   ├── __init__.py
│   └── database.py
├── main.py                 # 应用入口
└── cli.py                  # CLI测试工具
```

## API 端点

| 方法 | 路径 | 描述 |
|------|------|------|
| GET | /api/health | 健康检查 |
| GET | /api/prices | 获取ETF价格 |
| GET | /api/portfolio | 组合概况 |
| GET | /api/rebalance | 再平衡状态 |
| GET | /api/risk | 风险状态 |
| POST | /api/signal | 信号触发 |
| POST | /api/grid | 网格操作 |

## CLI 测试

```bash
# 运行所有测试
docker exec maquant-backend python cli.py 9

# 测试单独模块
docker exec maquant-backend python cli.py 1  # 战略配置
docker exec maquant-backend python cli.py 2  # 再平衡
docker exec maquant-backend python cli.py 3  # 风险管理
docker exec maquant-backend python cli.py 4  # 信号引擎
docker exec maquant-backend python cli.py 5  # 网格策略
docker exec maquant-backend python cli.py 6  # 日终监控
docker exec maquant-backend python cli.py 7  # 微信推送
docker exec maquant-backend python cli.py 8  # 价格服务
```

## 核心服务

### config.py
- 战略资产配置
- 动态容忍区间 (K因子公式)
- ETF分类 (权益/债券/现金)

### portfolio.py
- 价格服务 (缓存+并发)
- 组合计算
- 实时价格获取

### rebalancing.py
- 阈值再平衡
- 季度再平衡
- 年度再平衡

### risk.py
- 回撤计算
- 风险预警等级
- 风险应对策略

### signal.py
- L1-L5 信号等级
- 触发源管理
- 信号推送

### grid.py
- 网格参数配置
- 破网机制
- 微信推送集成

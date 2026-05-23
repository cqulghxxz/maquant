# MAQuant Frontend

量化投资系统前端，基于 Vue 3 + TypeScript + Element Plus

## 目录结构

```
src/
├── components/        # 公共组件
│   ├── AlertTimeline.vue    # 风险警报时间线
│   ├── DeviationTable.vue    # 权重偏离表格
│   ├── RiskCard.vue          # 风险概览卡片
│   └── ValveCard.vue         # 安全阀卡片
├── views/             # 页面视图
├── router/            # 路由配置
├── stores/            # 状态管理
├── types/             # 类型定义
├── App.vue
└── main.ts
```

## 功能模块

| 模块 | 描述 |
|------|------|
| Dashboard | 系统总览 |
| Portfolio | 组合管理 |
| RiskView | 风险管理 |
| RebalanceView | 再平衡引擎 |
| GridView | 网格策略 |
| SignalView | 信号引擎 |
| Settings | 系统设置 |

## 开发

```bash
# 安装依赖
npm install

# 开发模式
npm run dev

# 构建
npm run build
```

## 技术栈

- Vue 3
- TypeScript
- Element Plus
- Vue Router
- Pinia
- Vite

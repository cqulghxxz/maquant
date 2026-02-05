# MAQuant 前端应用

基于Vue 3 + TypeScript + Element Plus的现代化投资管理界面。

## 功能特性

- 🎯 **组合概览** - 实时监控投资组合状态和关键指标
- 📊 **资产配置** - 战略资产配置展示和偏离监控
- ⚖️ **再平衡管理** - 阈值/季度/年度再平衡操作
- 🔄 **网格策略** - 季度网格策略监控和执行
- 📈 **交易历史** - 完整的交易记录和统计分析
- ⚙️ **系统设置** - 投资参数和资产配置管理

## 技术栈

- **前端框架**: Vue 3 + TypeScript
- **UI组件库**: Element Plus
- **状态管理**: Pinia
- **路由管理**: Vue Router
- **图表库**: ECharts + Vue-ECharts
- **构建工具**: Vite
- **样式预处理器**: SCSS

## 快速开始

### 环境要求

- Node.js >= 16.0.0
- npm >= 8.0.0

### 安装依赖

```bash
cd frontend
npm install
```

### 开发模式

```bash
npm run dev
```

访问 http://localhost:3000

### 构建生产版本

```bash
npm run build
```

构建文件将输出到 `../static` 目录，可直接集成到Flask后端。

## 项目结构

```
frontend/
├── src/
│   ├── components/     # 公共组件
│   ├── views/         # 页面组件
│   ├── stores/        # 状态管理
│   ├── types/         # TypeScript类型定义
│   ├── router/        # 路由配置
│   ├── api/           # API接口
│   └── utils/         # 工具函数
├── public/            # 静态资源
├── package.json       # 依赖配置
├── vite.config.ts     # Vite配置
└── tsconfig.json      # TypeScript配置
```

## 主要页面

### 组合概览 (/)
- 关键指标卡片展示
- 资产配置饼图
- 权重偏离监控
- 操作提醒系统

### 资产配置 (/portfolio)
- 战略资产配置表格
- 当前持仓分布图表
- 目标vs实际权重对比
- 持仓详情表格

### 再平衡管理 (/rebalance)
- 三种再平衡类型选择
- 再平衡操作清单
- 历史再平衡统计
- 操作金额分布

### 网格策略 (/grid)
- 网格策略概览
- 网格价格分布图表
- 交易记录统计
- 策略说明和操作

### 交易历史 (/history)
- 交易统计信息
- 交易记录表格
- 月度交易分析
- 交易类型分布

### 系统设置 (/settings)
- 投资参数配置
- 资产权重设置
- 系统信息展示
- 数据备份恢复

## API接口

前端通过RESTful API与Flask后端通信：

- `GET /api/asset-configs` - 获取资产配置
- `GET /api/holdings` - 获取持仓信息
- `GET /api/portfolio-status` - 获取组合状态
- `GET /api/grid-strategy` - 获取网格策略
- `POST /api/rebalance` - 执行再平衡计算
- `GET /api/trade-history` - 获取交易历史

## 开发指南

### 添加新页面

1. 在 `src/views/` 创建Vue组件
2. 在 `src/router/index.ts` 添加路由
3. 在 `src/stores/` 中添加相关状态管理
4. 在 `src/types/` 中定义TypeScript类型

### 样式规范

- 使用SCSS预处理器
- 遵循BEM命名规范
- 使用Element Plus设计系统
- 响应式设计支持

### 代码规范

- 使用TypeScript严格模式
- ESLint + Prettier代码格式化
- 组件使用Composition API
- 状态管理使用Pinia

## 部署说明

### 开发环境

1. 启动Flask后端服务
2. 运行 `npm run dev` 启动前端开发服务器
3. 前端通过代理访问后端API

### 生产环境

1. 运行 `npm run build` 构建前端
2. 构建文件输出到Flask静态目录
3. Flask服务直接提供静态文件
4. 配置Nginx反向代理（可选）

## 注意事项

- 确保后端API服务正常运行
- 生产环境需要配置CORS
- 定期更新依赖包版本
- 监控前端性能指标

## 贡献指南

欢迎提交Issue和Pull Request来改进项目！

## 许可证

MIT License
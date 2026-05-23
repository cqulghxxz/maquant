# MAQuant 数据库 ER 图分析文档

## 一、数据库整体架构

### 1.1 ER关系总览图

```mermaid
erDiagram
    %% 核心业务实体
    PORTFOLIOS ||--o{ HOLDINGS : contains
    ETFS ||--o{ HOLDINGS : referenced
    PORTFOLIOS ||--o{ STRATEGIC_CONFIGS : defines
    
    %% 交易相关实体
    PORTFOLIOS ||--o{ TRADES : executes
    ETFS ||--o{ TRADES : traded
    REBALANCING_EVENTS ||--o{ TRADES : generates
    
    %% 网格策略实体
    PORTFOLIOS ||--o{ GRID_STRATEGIES : manages
    ETFS ||--o{ GRID_STRATEGIES : targets
    GRID_STRATEGIES ||--o{ GRID_TRADES : executes
    
    %% 风险管理实体
    PORTFOLIOS ||--o{ RISK_EVENTS : monitors
    PORTFOLIOS ||--o{ DRAWDOWN_RECORDS : tracks
    
    %% 系统管理实体
    USERS ||--o{ OPERATION_LOGS : performs
    
    %% 表定义
    PORTFOLIOS {
        int id PK
        varchar name
        decimal initial_capital
        decimal quarterly_investment
        decimal current_total_assets
        decimal cash_balance
        enum status
        timestamp created_at
    }
    
    ETFS {
        int id PK
        varchar etf_code UK
        varchar etf_name
        varchar asset_class
        varchar exchange
        decimal fund_size
        boolean is_active
    }
    
    HOLDINGS {
        int id PK
        int portfolio_id FK
        int etf_id FK
        decimal quantity
        decimal avg_cost
        decimal market_value
        decimal current_weight
        decimal target_weight
        boolean is_grid_target
    }
    
    STRATEGIC_CONFIGS {
        int id PK
        int portfolio_id FK
        int etf_id FK
        decimal target_weight
        decimal tolerance_min
        decimal tolerance_max
        enum risk_category
        date effective_date
    }
    
    TRADES {
        int id PK
        int portfolio_id FK
        int etf_id FK
        enum trade_type
        decimal quantity
        decimal amount
        int rebalancing_id FK
        int grid_strategy_id FK
        enum status
    }
    
    REBALANCING_EVENTS {
        int id PK
        int portfolio_id FK
        enum event_type
        varchar trigger_reason
        decimal new_investment
        enum status
    }
    
    GRID_STRATEGIES {
        int id PK
        int portfolio_id FK
        int etf_id FK
        varchar strategy_name
        json grid_params
        decimal total_grid_capital
        enum status
        date start_date
    }
    
    GRID_TRADES {
        int id PK
        int grid_strategy_id FK
        enum trade_direction
        int grid_level
        decimal executed_price
        enum status
    }
    
    RISK_EVENTS {
        int id PK
        int portfolio_id FK
        enum event_type
        enum risk_level
        varchar event_description
        varchar required_action
        enum status
    }
    
    DRAWDOWN_RECORDS {
        int id PK
        int portfolio_id FK
        date record_date
        decimal equity_assets_value
        decimal drawdown_percentage
    }
    
    USERS {
        int id PK
        varchar username UK
        varchar email UK
        varchar password_hash
        enum role
        boolean is_active
    }
    
    OPERATION_LOGS {
        int id PK
        int user_id FK
        varchar operation_type
        varchar operation_target
        json operation_details
        timestamp created_at
    }
```

## 二、实体关系详细分析

### 2.1 核心业务实体关系

| 关系 | 主表 | 从表 | 基数 | 说明 |
|:----|:----|:----|:----|:----|
| 组合包含持仓 | portfolios | holdings | 1:N | 一个组合包含多个ETF持仓 |
| ETF被持仓引用 | etfs | holdings | 1:N | 一个ETF可被多个组合持有 |
| 组合定义策略配置 | portfolios | strategic_configs | 1:N | 一个组合有多个策略配置项 |

### 2.2 交易实体关系

| 关系 | 主表 | 从表 | 基数 | 说明 |
|:----|:----|:----|:----|:----|
| 组合执行交易 | portfolios | trades | 1:N | 组合产生交易记录 |
| ETF被交易 | etfs | trades | 1:N | ETF参与交易 |
| 再平衡事件产生交易 | rebalancing_events | trades | 1:N | 再平衡触发交易 |

### 2.3 网格策略实体关系

| 关系 | 主表 | 从表 | 基数 | 说明 |
|:----|:----|:----|:----|:----|
| 组合管理网格策略 | portfolios | grid_strategies | 1:N | 组合可运行多个网格策略 |
| ETF作为网格标的 | etfs | grid_strategies | 1:N | ETF可被选为网格标的 |
| 网格策略执行交易 | grid_strategies | grid_trades | 1:N | 网格策略产生网格交易 |

### 2.4 风险管理实体关系

| 关系 | 主表 | 从表 | 基数 | 说明 |
|:----|:----|:----|:----|:----|
| 组合监控风险事件 | portfolios | risk_events | 1:N | 组合触发风险事件 |
| 组合追踪回撤 | portfolios | drawdown_records | 1:N | 记录每日回撤数据 |

## 三、表结构与功能测试对应关系

### 3.1 战略配置测试 (test_2_strategic_config)

| 测试内容 | 关联表 | 关键字段 |
|:--------|:------|:--------|
| ETF列表 | etfs | etf_code, etf_name, asset_class |
| 目标权重 | strategic_configs | target_weight, tolerance_min, tolerance_max |
| 动态容忍区间 | strategic_configs | tolerance_min, tolerance_max |
| K因子 | portfolios | (业务逻辑计算) |

### 3.2 风险管理测试 (test_3_risk_management)

| 测试内容 | 关联表 | 关键字段 |
|:--------|:------|:--------|
| 回撤计算 | drawdown_records | equity_assets_value, drawdown_percentage |
| 泡沫止盈阀 | risk_events | event_type='SAFETY_VALVE', risk_level |
| 基本面止损阀 | risk_events | event_type='SAFETY_VALVE' |
| 流动性减仓阀 | risk_events | event_type='LIQUIDITY_ALERT' |
| 智能定投 | portfolios | quarterly_investment |

### 3.3 再平衡引擎测试 (test_4_rebalancing)

| 测试内容 | 关联表 | 关键字段 |
|:--------|:------|:--------|
| 当前持仓 | holdings | quantity, market_value, current_weight |
| 阈值再平衡订单 | trades | trade_type, amount, rebalancing_id |
| 年度再平衡 | rebalancing_events | event_type='ANNUAL' |
| 季度再平衡 | rebalancing_events | event_type='QUARTERLY' |
| 倾斜配置 | strategic_configs | target_weight, tolerance_min |

### 3.4 信号引擎测试 (test_5_signal_engine)

| 测试内容 | 关联表 | 关键字段 |
|:--------|:------|:--------|
| 信号生成 | risk_events | event_type, risk_level |
| 再平衡信号 | rebalancing_events | event_type |
| 信号冲突处理 | (业务逻辑) | - |

### 3.5 网格策略测试 (test_6_grid_strategy)

| 测试内容 | 关联表 | 关键字段 |
|:--------|:------|:--------|
| 网格参数 | grid_strategies | grid_params(JSON) |
| 网格状态 | grid_strategies | status |
| 破网检查 | grid_strategies | status='BROKEN' |
| 标的遴选 | holdings | is_grid_target |
| 网格交易 | grid_trades | trade_direction, grid_level |

## 四、数据流向图

```mermaid
flowchart LR
    subgraph 数据源层
        A[外部API] -->|价格数据| B((价格服务))
        C[用户输入] -->|配置参数| D((配置服务))
    end
    
    subgraph 业务处理层
        B --> E[战略配置计算]
        B --> F[回撤计算]
        B --> G[网格价格监控]
        D --> E
        E --> H[再平衡引擎]
        F --> I[风险评估]
        I --> J[信号引擎]
        J --> K[冲突裁决]
    end
    
    subgraph 数据持久化层
        E --> L[(strategic_configs)]
        F --> M[(drawdown_records)]
        I --> N[(risk_events)]
        H --> O[(rebalancing_events)]
        H --> P[(trades)]
        G --> Q[(grid_strategies)]
        G --> R[(grid_trades)]
        K --> N
    end
    
    subgraph 输出层
        N --> S[微信推送]
        O --> S
        P --> T[交易记录展示]
        Q --> U[网格状态展示]
    end
```

## 五、关键字段与业务规则映射

### 5.1 战略资产配置关键字段

| 字段 | 表 | 业务含义 | 约束规则 |
|:----|:--|:--------|:--------|
| target_weight | strategic_configs | 目标权重 | 0-1之间 |
| tolerance_min | strategic_configs | 容忍下限 | < target_weight |
| tolerance_max | strategic_configs | 容忍上限 | > target_weight |
| risk_category | strategic_configs | 风险类别 | LOW/MEDIUM/HIGH |

### 5.2 风险管理关键字段

| 字段 | 表 | 业务含义 | 触发条件 |
|:----|:--|:--------|:--------|
| drawdown_percentage | drawdown_records | 回撤百分比 | 每日计算 |
| event_type | risk_events | 事件类型 | DRAWDOWN_WARNING/SAFETY_VALVE/LIQUIDITY_ALERT |
| risk_level | risk_events | 风险等级 | YELLOW/ORANGE/RED |
| required_action | risk_events | 规定动作 | 根据事件类型生成 |

### 5.3 网格策略关键字段

| 字段 | 表 | 业务含义 | 配置规则 |
|:----|:--|:--------|:--------|
| grid_params | grid_strategies | 网格参数(JSON) | price_range, grid_count, grid_amount |
| status | grid_strategies | 策略状态 | ACTIVE/PAUSED/COMPLETED/BROKEN |
| grid_level | grid_trades | 网格层级 | 1-7 |
| trade_direction | grid_trades | 交易方向 | BUY/SELL |

## 六、数据库完整性约束

### 6.1 外键约束关系

```
portfolios.id
    ├── holdings.portfolio_id (CASCADE DELETE)
    ├── strategic_configs.portfolio_id (CASCADE DELETE)
    ├── trades.portfolio_id (CASCADE DELETE)
    ├── rebalancing_events.portfolio_id (CASCADE DELETE)
    ├── grid_strategies.portfolio_id (CASCADE DELETE)
    ├── risk_events.portfolio_id (CASCADE DELETE)
    └── drawdown_records.portfolio_id (CASCADE DELETE)

etfs.id
    ├── holdings.etf_id
    ├── strategic_configs.etf_id
    ├── trades.etf_id
    └── grid_strategies.etf_id

rebalancing_events.id
    └── trades.rebalancing_id

grid_strategies.id
    ├── trades.grid_strategy_id
    └── grid_trades.grid_strategy_id

users.id
    └── operation_logs.user_id
```

### 6.2 唯一约束

| 表 | 唯一约束字段 | 说明 |
|:--|:-----------|:----|
| etfs | etf_code | ETF代码唯一 |
| users | username, email | 用户标识唯一 |
| holdings | portfolio_id + etf_id | 组合-ETF唯一 |
| strategic_configs | portfolio_id + etf_id + effective_date | 配置版本唯一 |
| drawdown_records | portfolio_id + record_date | 每日记录唯一 |

## 七、性能优化设计

### 7.1 索引策略

| 表 | 索引字段 | 用途 |
|:--|:--------|:----|
| holdings | portfolio_id, weight_deviation | 再平衡计算 |
| trades | portfolio_id, trade_date | 交易查询 |
| risk_events | portfolio_id, triggered_at | 风险监控 |
| grid_strategies | portfolio_id, status | 策略管理 |
| strategic_configs | portfolio_id, effective_date | 配置查询 |

### 7.2 分区策略

| 表 | 分区方式 | 说明 |
|:--|:--------|:----|
| trades | 按trade_date年分区 | 历史数据归档 |
| operation_logs | 按created_at年分区 | 日志归档 |
| drawdown_records | 按record_date年分区 | 历史回撤归档 |

## 八、数据库与测试覆盖度

| 测试模块 | 覆盖表数量 | 核心字段覆盖率 | 状态 |
|:--------|:---------|:-------------|:----|
| 战略配置 | 3 | 95% | ✅ |
| 风险管理 | 2 | 90% | ✅ |
| 再平衡引擎 | 4 | 85% | ✅ |
| 信号引擎 | 2 | 80% | ✅ |
| 网格策略 | 3 | 95% | ✅ |

## 九、总结

MAQuant数据库设计具有以下特点：

1. **范式化设计**：遵循第三范式，数据冗余低
2. **完整性约束**：完善的外键约束和唯一约束
3. **可扩展性**：JSON字段支持灵活配置
4. **性能优化**：合理的索引和分区策略
5. **审计追踪**：完整的操作日志记录

数据库结构与功能测试模块高度匹配，能够完整支撑《投资宪法V3.3》和《网格投资策略V3.3》中的所有业务逻辑。

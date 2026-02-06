# MAQuant API接口设计文档 (V1.0)

**文档编号:** B3-API接口设计.md  
**版本:** V1.0  
**生效日期:** 2026-02-05  
**编制人:** MAQuant技术团队  

---

## 1. API设计概述

### 1.1 设计原则
- **RESTful风格**: 遵循REST架构约束
- **资源导向**: 以业务资源为核心设计API
- **统一响应格式**: 标准化的成功/错误响应结构
- **版本控制**: 支持API版本演进
- **安全性**: 完善的认证和授权机制

### 1.2 技术规范
| 项目 | 规范 |
|------|------|
| 协议 | HTTPS |
| 数据格式 | JSON |
| 字符编码 | UTF-8 |
| 认证方式 | JWT Token |
| 版本控制 | URL路径版本(v1) |

### 1.3 基础URL
- **生产环境**: https://api.maquant.com/v1 开发环境: http://localhost:5000/v1
---

## 2. 认证授权接口

### 2.1 用户登录
```http
POST /auth/login
Content-Type: application/json

请求体:
{
  "username": "string, required, 用户名",
  "password": "string, required, 密码"
}

响应体:
{
  "code": 200,
  "message": "登录成功",
  "data": {
    "token": "jwt_token_string",
    "user": {
      "id": 1,
      "username": "admin",
      "role": "ADMIN",
      "last_login": "2026-02-05T10:30:00Z"
    }
  }
}
```

### 2.2 Token刷新
```http
POST /auth/refresh
Authorization: Bearer {token}

响应体:
{
  "code": 200,
  "message": "Token刷新成功",
  "data": {
    "token": "new_jwt_token_string"
  }
}
```

### 2.3 用户登出
```http
POST /auth/logout
Authorization: Bearer {token}

响应体:
{
  "code": 200,
  "message": "登出成功",
  "data": null
}
```

---

## 3. 投资组合管理接口

### 3.1 获取组合列表
```http
GET /portfolios
Authorization: Bearer {token}
Query参数:
  page: integer, optional, 页码(默认1)
  size: integer, optional, 每页数量(默认20)

响应体:
{
  "code": 200,
  "message": "获取成功",
  "data": {
    "items": [
      {
        "id": 1,
        "name": "进取型传子组合",
        "description": "长期增长投资组合",
        "current_total_assets": 390970.00,
        "equity_assets_value": 92430.00,
        "cash_balance": 298540.00,
        "status": "ACTIVE",
        "created_at": "2026-01-01T00:00:00Z"
      }
    ],
    "total": 1,
    "page": 1,
    "size": 20
  }
}
```

### 3.2 获取组合详情
```http
GET /portfolios/{portfolio_id}
Authorization: Bearer {token}

响应体:
{
  "code": 200,
  "message": "获取成功",
  "data": {
    "id": 1,
    "name": "进取型传子组合",
    "description": "长期增长投资组合",
    "initial_capital": 300000.00,
    "annual_investment": 30000.00,
    "current_total_assets": 390970.00,
    "equity_assets_value": 92430.00,
    "cash_balance": 298540.00,
    "investment_horizon_years": 8,
    "start_date": "2026-01-01",
    "status": "ACTIVE",
    "risk_level": "MEDIUM",
    "created_at": "2026-01-01T00:00:00Z",
    "updated_at": "2026-02-05T10:30:00Z"
  }
}
```

### 3.3 更新组合配置
```http
PUT /portfolios/{portfolio_id}
Authorization: Bearer {token}
Content-Type: application/json

请求体:
{
  "name": "string, optional, 组合名称",
  "description": "string, optional, 组合描述",
  "annual_investment": "number, optional, 年度定投金额",
  "risk_level": "string, optional, 风险等级(LOW/MEDIUM/HIGH)"
}

响应体:
{
  "code": 200,
  "message": "更新成功",
  "data": {
    "id": 1,
    "updated_fields": ["name", "annual_investment"]
  }
}
```

---

## 4. 持仓管理接口

### 4.1 获取持仓列表
```http
GET /portfolios/{portfolio_id}/holdings
Authorization: Bearer {token}
Query参数:
  include_weights: boolean, optional, 是否包含权重计算(默认true)

响应体:
{
  "code": 200,
  "message": "获取成功",
  "data": {
    "portfolio_id": 1,
    "total_assets": 390970.00,
    "holdings": [
      {
        "id": 1,
        "etf_code": "510330.XSHG",
        "etf_name": "沪深300ETF",
        "quantity": 8500.0000,
        "avg_cost": 3.5000,
        "market_price": 3.5000,
        "market_value": 29750.00,
        "current_weight": 0.0761,
        "target_weight": 0.3000,
        "weight_deviation": -0.2239,
        "unrealized_pnl": 0.00,
        "pnl_percentage": 0.0000,
        "is_grid_target": false,
        "tolerance_min": 0.2500,
        "tolerance_max": 0.3500
      }
    ]
  }
}
```

### 4.2 更新持仓价格
```http
PUT /portfolios/{portfolio_id}/holdings/prices
Authorization: Bearer {token}
Content-Type: application/json

请求体:
{
  "price_updates": [
    {
      "etf_code": "510330.XSHG",
      "market_price": 3.5200
    },
    {
      "etf_code": "159915.XSHE", 
      "market_price": 1.6800
    }
  ]
}

响应体:
{
  "code": 200,
  "message": "价格更新成功",
  "data": {
    "updated_count": 2,
    "total_assets_change": 1500.00
  }
}
```

### 4.3 获取权重偏离分析
```http
GET /portfolios/{portfolio_id}/holdings/weight-analysis
Authorization: Bearer {token}

响应体:
{
  "code": 200,
  "message": "获取成功",
  "data": {
    "portfolio_id": 1,
    "analysis_date": "2026-02-05",
    "total_deviation": 0.4500,
    "deviations": [
      {
        "etf_code": "510330.XSHG",
        "etf_name": "沪深300ETF",
        "current_weight": 0.0761,
        "target_weight": 0.3000,
        "deviation": -0.2239,
        "status": "BELOW_TOLERANCE",
        "tolerance_violated": true
      },
      {
        "etf_code": "511260.XSHG",
        "etf_name": "国债ETF",
        "current_weight": 0.7636,
        "target_weight": 0.1000,
        "deviation": 0.6636,
        "status": "ABOVE_TOLERANCE", 
        "tolerance_violated": true
      }
    ],
    "rebalancing_recommended": true
  }
}
```

---

## 5. 再平衡策略接口

### 5.1 触发再平衡计算
```http
POST /portfolios/{portfolio_id}/rebalancing/calculate
Authorization: Bearer {token}
Content-Type: application/json

请求体:
{
  "rebalancing_type": "string, required, 再平衡类型(THRESHOLD/QUARTERLY/ANNUAL)",
  "new_investment": "number, optional, 新增投资金额",
  "trigger_reason": "string, required, 触发原因"
}

响应体:
{
  "code": 200,
  "message": "再平衡计算完成",
  "data": {
    "rebalancing_id": 123,
    "portfolio_id": 1,
    "rebalancing_type": "QUARTERLY",
    "current_total_assets": 390970.00,
    "new_investment": 7500.00,
    "new_total_assets": 398470.00,
    "operations": [
      {
        "etf_code": "510330.XSHG",
        "etf_name": "沪深300ETF",
        "operation": "BUY",
        "target_amount": 119541.00,
        "current_amount": 29750.00,
        "operation_amount": 89791.00,
        "estimated_quantity": 25500,
        "reason": "权重偏离过大，需要补仓"
      },
      {
        "etf_code": "511260.XSHG",
        "etf_name": "国债ETF", 
        "operation": "SELL",
        "target_amount": 39847.00,
        "current_amount": 298540.00,
        "operation_amount": -258693.00,
        "estimated_quantity": -2550,
        "reason": "权重过高，需要减仓"
      }
    ],
    "grid_candidate": {
      "etf_code": "510330.XSHG",
      "etf_name": "沪深300ETF",
      "weight_deviation": -0.2239,
      "recommended": true
    }
  }
}
```

### 5.2 执行再平衡操作
```http
POST /portfolios/{portfolio_id}/rebalancing/{rebalancing_id}/execute
Authorization: Bearer {token}
Content-Type: application/json

请求体:
{
  "confirm": "boolean, required, 确认执行",
  "execution_mode": "string, optional, 执行模式(MANUAL/AUTO)"
}

响应体:
{
  "code": 200,
  "message": "再平衡执行完成",
  "data": {
    "rebalancing_id": 123,
    "portfolio_id": 1,
    "executed_operations": 2,
    "total_amount": 348484.00,
    "execution_time": "2026-02-05T10:35:00Z",
    "trades": [
      {
        "trade_id": 456,
        "etf_code": "510330.XSHG",
        "operation": "BUY",
        "quantity": 25500,
        "price": 3.5200,
        "amount": 89760.00,
        "status": "EXECUTED"
      },
      {
        "trade_id": 457,
        "etf_code": "511260.XSHG",
        "operation": "SELL", 
        "quantity": 2550,
        "price": 101.50,
        "amount": 258825.00,
        "status": "EXECUTED"
      }
    ]
  }
}
```

### 5.3 获取再平衡历史
```http
GET /portfolios/{portfolio_id}/rebalancing/history
Authorization: Bearer {token}
Query参数:
  start_date: string, optional, 开始日期(YYYY-MM-DD)
  end_date: string, optional, 结束日期(YYYY-MM-DD)
  type: string, optional, 再平衡类型

响应体:
{
  "code": 200,
  "message": "获取成功",
  "data": {
    "items": [
      {
        "id": 123,
        "rebalancing_type": "QUARTERLY",
        "trigger_reason": "季度定投再平衡",
        "event_date": "2026-02-05",
        "current_total_assets": 390970.00,
        "new_investment": 7500.00,
        "status": "COMPLETED",
        "executed_operations": 2,
        "created_at": "2026-02-05T10:30:00Z"
      }
    ],
    "total": 1
  }
}
```

---

## 6. 网格策略接口

### 6.1 创建网格策略
```http
POST /portfolios/{portfolio_id}/grid-strategies
Authorization: Bearer {token}
Content-Type: application/json

请求体:
{
  "etf_code": "string, required, ETF代码",
  "strategy_name": "string, required, 策略名称",
  "grid_params": {
    "price_range": 0.15,
    "grid_count": 7,
    "grid_amount": 1500,
    "current_price": 3.5200
  },
  "total_capital": 10500.00
}

响应体:
{
  "code": 200,
  "message": "网格策略创建成功",
  "data": {
    "grid_strategy_id": 789,
    "portfolio_id": 1,
    "etf_code": "510330.XSHG",
    "strategy_name": "沪深300ETF网格策略",
    "status": "ACTIVE",
    "grid_params": {
      "price_range": 0.15,
      "grid_count": 7,
      "grid_amount": 1500,
      "current_price": 3.5200,
      "upper_limit": 4.0480,
      "lower_limit": 2.9920
    },
    "total_capital": 10500.00,
    "available_capital": 10500.00,
    "start_date": "2026-02-05"
  }
}
```

### 6.2 获取网格策略状态
```http
GET /portfolios/{portfolio_id}/grid-strategies/{strategy_id}
Authorization: Bearer {token}

响应体:
{
  "code": 200,
  "message": "获取成功",
  "data": {
    "id": 789,
    "portfolio_id": 1,
    "etf_code": "510330.XSHG",
    "strategy_name": "沪深300ETF网格策略",
    "status": "ACTIVE",
    "grid_params": {
      "price_range": 0.15,
      "grid_count": 7,
      "grid_amount": 1500,
      "current_price": 3.5200,
      "upper_limit": 4.0480,
      "lower_limit": 2.9920
    },
    "total_capital": 10500.00,
    "used_capital": 3000.00,
    "available_capital": 7500.00,
    "total_profit": 150.00,
    "completed_trades_count": 1,
    "current_grid_level": 3,
    "start_date": "2026-02-05",
    "grid_trades": [
      {
        "id": 101,
        "trade_direction": "BUY",
        "grid_level": 3,
        "trigger_price": 3.4000,
        "executed_price": 3.3950,
        "quantity": 441.83,
        "trade_amount": 1500.00,
        "status": "EXECUTED",
        "executed_at": "2026-02-05T11:00:00Z"
      }
    ]
  }
}
```

### 6.3 终止网格策略
```http
POST /portfolios/{portfolio_id}/grid-strategies/{strategy_id}/terminate
Authorization: Bearer {token}
Content-Type: application/json

请求体:
{
  "termination_reason": "string, required, 终止原因",
  "merge_to_portfolio": "boolean, optional, 是否合并到主组合(默认true)"
}

响应体:
{
  "code": 200,
  "message": "网格策略终止成功",
  "data": {
    "grid_strategy_id": 789,
    "termination_reason": "季度重置",
    "merged_assets": {
      "cash": 7500.00,
      "holdings": 441.83
    },
    "total_profit": 150.00,
    "terminated_at": "2026-02-05T14:00:00Z"
  }
}
```

---

## 7. 风险管理接口

### 7.1 获取风险监控数据
```http
GET /portfolios/{portfolio_id}/risk-monitoring
Authorization: Bearer {token}

响应体:
{
  "code": 200,
  "message": "获取成功",
  "data": {
    "portfolio_id": 1,
    "monitoring_date": "2026-02-05",
    "equity_assets_value": 92430.00,
    "equity_high_value": 95000.00,
    "drawdown_percentage": 0.0271,
    "risk_level": "NORMAL",
    "active_warnings": [],
    "safety_valves": [
      {
        "valve_type": "BUBBLE_PROFIT_TAKING",
        "status": "NORMAL",
        "trigger_conditions": [
          {
            "condition": "涨幅>80%",
            "current_value": "15%",
            "triggered": false
          },
          {
            "condition": "PE-TTM分位数>90%",
            "current_value": "65%",
            "triggered": false
          }
        ]
      }
    ]
  }
}
```

### 7.2 触发安全阀检查
```http
POST /portfolios/{portfolio_id}/risk/safety-valves/check
Authorization: Bearer {token}

响应体:
{
  "code": 200,
  "message": "安全阀检查完成",
  "data": {
    "portfolio_id": 1,
    "check_time": "2026-02-05T15:00:00Z",
    "triggered_valves": [],
    "recommended_actions": [],
    "overall_risk_level": "LOW"
  }
}
```

---

## 8. 系统管理接口

### 8.1 获取系统状态
```http
GET /system/status
Authorization: Bearer {token}

响应体:
{
  "code": 200,
  "message": "获取成功",
  "data": {
    "system_version": "1.0.0",
    "api_version": "v1",
    "server_time": "2026-02-05T16:00:00Z",
    "database_status": "HEALTHY",
    "cache_status": "HEALTHY",
    "external_apis": {
      "akshare": "ONLINE",
      "wechat_push": "ONLINE"
    },
    "performance_metrics": {
      "active_users": 1,
      "api_requests_today": 45,
      "average_response_time": 120
    }
  }
}
```

### 8.2 获取操作日志
```http
GET /system/operation-logs
Authorization: Bearer {token}
Query参数:
  start_date: string, optional
  end_date: string, optional  
  operation_type: string, optional
  user_id: integer, optional

响应体:
{
  "code": 200,
  "message": "获取成功",
  "data": {
    "items": [
      {
        "id": 1,
        "user_id": 1,
        "username": "admin",
        "operation_type": "REBALANCING_EXECUTE",
        "operation_target": "portfolio_1",
        "operation_details": {
          "rebalancing_id": 123,
          "executed_operations": 2
        },
        "ip_address": "192.168.1.100",
        "created_at": "2026-02-05T10:35:00Z"
      }
    ],
    "total": 1
  }
}
```

---

## 9. 错误处理规范

### 9.1 统一错误响应格式
```json
{
  "code": 400,
  "message": "错误描述",
  "data": null,
  "error_details": {
    "field": "具体字段错误信息",
    "constraint": "违反的约束条件"
  }
}
```

### 9.2 常见错误码
| 错误码 | 描述 | 解决方案 |
|--------|------|----------|
| 400 | 请求参数错误 | 检查请求参数格式和必填字段 |
| 401 | 未授权访问 | 检查Token是否有效或已过期 |
| 403 | 权限不足 | 检查用户角色和权限 |
| 404 | 资源不存在 | 检查资源ID是否正确 |
| 429 | 请求频率过高 | 降低请求频率 |
| 500 | 服务器内部错误 | 联系系统管理员 |

### 9.3 限流策略
- 普通接口: 1000次/小时
- 重要接口: 100次/小时  
- 高风险接口: 10次/小时

---

## 10. API文档维护

### 10.1 版本管理策略
- 主版本变更: 不兼容的API修改
- 次版本变更: 新增功能，向后兼容
- 修订版本: Bug修复，完全兼容

### 10.2 文档更新流程
1. API变更申请
2. 版本号更新
3. 接口测试验证
4. 文档更新发布
5. 客户端适配通知

本API接口设计文档为MAQuant系统提供了完整的接口规范，确保前后端协作的顺畅和系统功能的完整性。


```python

```

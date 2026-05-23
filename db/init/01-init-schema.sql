-- MAQuant 数据库初始化脚本 - 完整版本
-- 版本: 3.3
-- 创建时间: 2026-05-23

-- 设置连接字符集（解决中文乱码问题）
SET NAMES utf8mb4;
SET character_set_connection = utf8mb4;
SET character_set_client = utf8mb4;
SET character_set_results = utf8mb4;

-- 创建数据库（如果不存在）
CREATE DATABASE IF NOT EXISTS maquant CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

-- 创建数据库用户（如果不存在）
CREATE USER IF NOT EXISTS 'maquant'@'%' IDENTIFIED BY 'maquant@lgh740729';
GRANT ALL PRIVILEGES ON maquant.* TO 'maquant'@'%';
FLUSH PRIVILEGES;

USE maquant;

-- ==================== 核心业务表 ====================

-- 1. ETF基础信息表
DROP TABLE IF EXISTS etfs;
CREATE TABLE etfs (
    id INT AUTO_INCREMENT PRIMARY KEY COMMENT 'ETF ID',
    etf_code VARCHAR(20) NOT NULL UNIQUE COMMENT 'ETF代码',
    etf_name VARCHAR(100) NOT NULL COMMENT 'ETF名称',
    asset_class VARCHAR(50) NOT NULL COMMENT '资产类别',
    description TEXT COMMENT 'ETF描述',
    exchange VARCHAR(10) NOT NULL COMMENT '交易所',
    currency VARCHAR(3) DEFAULT 'CNY' COMMENT '交易货币',
    min_trade_unit INT DEFAULT 100 COMMENT '最小交易单位(手)',
    fund_size DECIMAL(15,2) COMMENT '基金规模(亿元)',
    management_fee DECIMAL(5,4) COMMENT '管理费率',
    tracking_error DECIMAL(5,4) COMMENT '跟踪误差',
    is_active BOOLEAN DEFAULT TRUE COMMENT '是否活跃',
    listing_date DATE COMMENT '上市日期',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
    INDEX idx_etf_code (etf_code),
    INDEX idx_asset_class (asset_class)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='ETF基础信息表';

-- 2. 投资组合表
DROP TABLE IF EXISTS portfolios;
CREATE TABLE portfolios (
    id INT AUTO_INCREMENT PRIMARY KEY COMMENT '组合ID',
    name VARCHAR(100) NOT NULL COMMENT '组合名称',
    description TEXT COMMENT '组合描述',
    initial_capital DECIMAL(15,2) NOT NULL DEFAULT 300000.00 COMMENT '初始资金(元)',
    annual_investment DECIMAL(15,2) NOT NULL DEFAULT 30000.00 COMMENT '年度定投金额(元)',
    quarterly_investment DECIMAL(15,2) NOT NULL DEFAULT 7500.00 COMMENT '季度定投金额(元)',
    current_total_assets DECIMAL(15,2) DEFAULT 0.00 COMMENT '当前总资产',
    equity_assets_value DECIMAL(15,2) DEFAULT 0.00 COMMENT '权益类资产市值',
    cash_balance DECIMAL(15,2) DEFAULT 0.00 COMMENT '现金余额',
    investment_horizon_years INT NOT NULL DEFAULT 8 COMMENT '投资期限(年)',
    start_date DATE NOT NULL COMMENT '开始日期',
    expected_end_date DATE COMMENT '预期结束日期',
    status ENUM('ACTIVE', 'SUSPENDED', 'COMPLETED') DEFAULT 'ACTIVE' COMMENT '组合状态',
    risk_level ENUM('LOW', 'MEDIUM', 'HIGH') DEFAULT 'MEDIUM' COMMENT '风险等级',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
    created_by VARCHAR(50) DEFAULT 'system' COMMENT '创建人',
    INDEX idx_status (status),
    INDEX idx_risk_level (risk_level)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='投资组合主表';

-- 3. 持仓记录表
DROP TABLE IF EXISTS holdings;
CREATE TABLE holdings (
    id INT AUTO_INCREMENT PRIMARY KEY COMMENT '持仓ID',
    portfolio_id INT NOT NULL COMMENT '组合ID',
    etf_id INT NOT NULL COMMENT 'ETF ID',
    quantity DECIMAL(15,4) NOT NULL DEFAULT 0.0000 COMMENT '持仓数量',
    available_quantity DECIMAL(15,4) NOT NULL DEFAULT 0.0000 COMMENT '可用数量',
    avg_cost DECIMAL(10,4) NOT NULL DEFAULT 0.0000 COMMENT '平均成本',
    total_cost DECIMAL(15,2) NOT NULL DEFAULT 0.00 COMMENT '总成本',
    market_price DECIMAL(10,4) NOT NULL DEFAULT 0.0000 COMMENT '市场价格',
    market_value DECIMAL(15,2) NOT NULL DEFAULT 0.00 COMMENT '市值',
    current_weight DECIMAL(5,4) NOT NULL DEFAULT 0.0000 COMMENT '当前权重',
    target_weight DECIMAL(5,4) NOT NULL DEFAULT 0.0000 COMMENT '目标权重',
    weight_deviation DECIMAL(5,4) NOT NULL DEFAULT 0.0000 COMMENT '权重偏离度',
    unrealized_pnl DECIMAL(15,2) NOT NULL DEFAULT 0.00 COMMENT '浮动盈亏',
    pnl_percentage DECIMAL(8,4) NOT NULL DEFAULT 0.0000 COMMENT '盈亏百分比',
    is_grid_target BOOLEAN DEFAULT FALSE COMMENT '是否为网格标的',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
    last_price_update TIMESTAMP NULL COMMENT '最后价格更新时间',
    FOREIGN KEY (portfolio_id) REFERENCES portfolios(id) ON DELETE CASCADE,
    FOREIGN KEY (etf_id) REFERENCES etfs(id),
    UNIQUE INDEX uk_portfolio_etf (portfolio_id, etf_id),
    INDEX idx_weight_deviation (weight_deviation),
    INDEX idx_is_grid_target (is_grid_target)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='持仓记录表';

-- ==================== 策略配置表 ====================

-- 4. 战略资产配置表
DROP TABLE IF EXISTS strategic_configs;
CREATE TABLE strategic_configs (
    id INT AUTO_INCREMENT PRIMARY KEY COMMENT '配置ID',
    portfolio_id INT NOT NULL COMMENT '组合ID',
    etf_id INT NOT NULL COMMENT 'ETF ID',
    target_weight DECIMAL(5,4) NOT NULL COMMENT '目标权重',
    tolerance_min DECIMAL(5,4) NOT NULL COMMENT '容忍下限',
    tolerance_max DECIMAL(5,4) NOT NULL COMMENT '容忍上限',
    asset_role VARCHAR(50) NOT NULL COMMENT '资产角色',
    risk_category ENUM('LOW', 'MEDIUM', 'HIGH') NOT NULL COMMENT '风险类别',
    rebalancing_priority INT NOT NULL DEFAULT 1 COMMENT '再平衡优先级',
    allow_auto_rebalancing BOOLEAN DEFAULT TRUE COMMENT '允许自动再平衡',
    effective_date DATE NOT NULL COMMENT '生效日期',
    expiration_date DATE COMMENT '失效日期',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
    FOREIGN KEY (portfolio_id) REFERENCES portfolios(id) ON DELETE CASCADE,
    FOREIGN KEY (etf_id) REFERENCES etfs(id),
    UNIQUE INDEX uk_portfolio_etf_date (portfolio_id, etf_id, effective_date),
    INDEX idx_effective_date (effective_date)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='战略资产配置表';

-- 5. 再平衡规则表
DROP TABLE IF EXISTS rebalancing_rules;
CREATE TABLE rebalancing_rules (
    id INT AUTO_INCREMENT PRIMARY KEY COMMENT '规则ID',
    portfolio_id INT NOT NULL COMMENT '组合ID',
    rule_type ENUM('THRESHOLD', 'QUARTERLY', 'ANNUAL', 'DIVIDEND') NOT NULL COMMENT '规则类型',
    rule_name VARCHAR(100) NOT NULL COMMENT '规则名称',
    description TEXT COMMENT '规则描述',
    trigger_condition JSON NOT NULL COMMENT '触发条件(JSON格式)',
    is_active BOOLEAN DEFAULT TRUE COMMENT '是否激活',
    execution_priority INT NOT NULL DEFAULT 1 COMMENT '执行优先级',
    max_execution_delay_days INT DEFAULT 3 COMMENT '最大执行延迟天数',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
    FOREIGN KEY (portfolio_id) REFERENCES portfolios(id) ON DELETE CASCADE,
    INDEX idx_rule_type (rule_type),
    INDEX idx_is_active (is_active)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='再平衡规则表';

-- ==================== 交易记录表 ====================

-- 6. 交易记录表
DROP TABLE IF EXISTS trades;
CREATE TABLE trades (
    id INT AUTO_INCREMENT PRIMARY KEY COMMENT '交易ID',
    portfolio_id INT NOT NULL COMMENT '组合ID',
    etf_id INT NOT NULL COMMENT 'ETF ID',
    trade_type ENUM('BUY', 'SELL', 'DIVIDEND') NOT NULL COMMENT '交易类型',
    trade_date DATE NOT NULL COMMENT '交易日期',
    trade_time TIME NOT NULL COMMENT '交易时间',
    quantity DECIMAL(15,4) NOT NULL COMMENT '交易数量',
    price DECIMAL(10,4) NOT NULL COMMENT '交易价格',
    amount DECIMAL(15,2) NOT NULL COMMENT '交易金额',
    commission DECIMAL(10,2) DEFAULT 0.00 COMMENT '交易佣金',
    stamp_duty DECIMAL(10,2) DEFAULT 0.00 COMMENT '印花税',
    rebalancing_id INT COMMENT '再平衡ID',
    grid_strategy_id INT COMMENT '网格策略ID',
    trade_reason VARCHAR(200) COMMENT '交易原因',
    status ENUM('PENDING', 'EXECUTED', 'CANCELLED', 'FAILED') DEFAULT 'EXECUTED' COMMENT '交易状态',
    executed_at TIMESTAMP NULL COMMENT '执行时间',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
    created_by VARCHAR(50) DEFAULT 'system' COMMENT '执行人',
    FOREIGN KEY (portfolio_id) REFERENCES portfolios(id) ON DELETE CASCADE,
    FOREIGN KEY (etf_id) REFERENCES etfs(id),
    INDEX idx_trade_date (trade_date),
    INDEX idx_trade_type (trade_type),
    INDEX idx_status (status)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='交易记录表';

-- 7. 再平衡事件表
DROP TABLE IF EXISTS rebalancing_events;
CREATE TABLE rebalancing_events (
    id INT AUTO_INCREMENT PRIMARY KEY COMMENT '事件ID',
    portfolio_id INT NOT NULL COMMENT '组合ID',
    event_type ENUM('THRESHOLD', 'QUARTERLY', 'ANNUAL', 'DIVIDEND') NOT NULL COMMENT '事件类型',
    trigger_reason VARCHAR(200) NOT NULL COMMENT '触发原因',
    event_date DATE NOT NULL COMMENT '事件日期',
    current_total_assets DECIMAL(15,2) NOT NULL COMMENT '当前总资产',
    new_investment DECIMAL(15,2) NOT NULL DEFAULT 0.00 COMMENT '新增投资',
    new_total_assets DECIMAL(15,2) NOT NULL COMMENT '新总资产',
    status ENUM('PENDING', 'CALCULATED', 'EXECUTING', 'COMPLETED', 'CANCELLED') DEFAULT 'PENDING' COMMENT '执行状态',
    calculated_at TIMESTAMP NULL COMMENT '计算完成时间',
    completed_at TIMESTAMP NULL COMMENT '执行完成时间',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
    FOREIGN KEY (portfolio_id) REFERENCES portfolios(id) ON DELETE CASCADE,
    INDEX idx_event_date (event_date),
    INDEX idx_event_type (event_type),
    INDEX idx_status (status)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='再平衡事件表';

-- ==================== 网格策略表 ====================

-- 8. 网格策略表
DROP TABLE IF EXISTS grid_strategies;
CREATE TABLE grid_strategies (
    id INT AUTO_INCREMENT PRIMARY KEY COMMENT '策略ID',
    portfolio_id INT NOT NULL COMMENT '组合ID',
    etf_id INT NOT NULL COMMENT 'ETF ID',
    strategy_name VARCHAR(100) NOT NULL COMMENT '策略名称',
    status ENUM('ACTIVE', 'PAUSED', 'COMPLETED', 'BROKEN') DEFAULT 'ACTIVE' COMMENT '策略状态',
    grid_params JSON NOT NULL COMMENT '网格参数(JSON格式)',
    total_grid_capital DECIMAL(15,2) NOT NULL COMMENT '网格总资金',
    used_capital DECIMAL(15,2) DEFAULT 0.00 COMMENT '已使用资金',
    available_capital DECIMAL(15,2) NOT NULL COMMENT '可用资金',
    start_date DATE NOT NULL COMMENT '开始日期',
    expected_end_date DATE COMMENT '预期结束日期',
    actual_end_date DATE COMMENT '实际结束日期',
    total_profit DECIMAL(15,2) DEFAULT 0.00 COMMENT '总收益',
    completed_trades_count INT DEFAULT 0 COMMENT '完成交易次数',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
    FOREIGN KEY (portfolio_id) REFERENCES portfolios(id) ON DELETE CASCADE,
    FOREIGN KEY (etf_id) REFERENCES etfs(id),
    INDEX idx_status (status),
    INDEX idx_start_date (start_date)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='网格策略表';

-- 9. 网格交易表
DROP TABLE IF EXISTS grid_trades;
CREATE TABLE grid_trades (
    id INT AUTO_INCREMENT PRIMARY KEY COMMENT '网格交易ID',
    grid_strategy_id INT NOT NULL COMMENT '网格策略ID',
    trade_direction ENUM('BUY', 'SELL') NOT NULL COMMENT '交易方向',
    grid_level INT NOT NULL COMMENT '网格层级',
    trigger_price DECIMAL(10,4) NOT NULL COMMENT '触发价格',
    quantity DECIMAL(15,4) NOT NULL COMMENT '交易数量',
    executed_price DECIMAL(10,4) NOT NULL COMMENT '执行价格',
    trade_amount DECIMAL(15,2) NOT NULL COMMENT '交易金额',
    status ENUM('PENDING', 'EXECUTED', 'CANCELLED') DEFAULT 'PENDING' COMMENT '交易状态',
    executed_at TIMESTAMP NULL COMMENT '执行时间',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
    FOREIGN KEY (grid_strategy_id) REFERENCES grid_strategies(id) ON DELETE CASCADE,
    INDEX idx_grid_level (grid_level),
    INDEX idx_status (status)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='网格交易表';

-- ==================== 风险管理表 ====================

-- 10. 风险事件表
DROP TABLE IF EXISTS risk_events;
CREATE TABLE risk_events (
    id INT AUTO_INCREMENT PRIMARY KEY COMMENT '事件ID',
    portfolio_id INT NOT NULL COMMENT '组合ID',
    event_type ENUM('DRAWDOWN_WARNING', 'SAFETY_VALVE', 'LIQUIDITY_ALERT') NOT NULL COMMENT '事件类型',
    risk_level ENUM('YELLOW', 'ORANGE', 'RED') NOT NULL COMMENT '风险等级',
    trigger_condition TEXT NOT NULL COMMENT '触发条件',
    event_description TEXT NOT NULL COMMENT '事件描述',
    required_action TEXT NOT NULL COMMENT '规定动作',
    status ENUM('TRIGGERED', 'ACKNOWLEDGED', 'RESOLVED') DEFAULT 'TRIGGERED' COMMENT '处理状态',
    triggered_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '触发时间',
    resolved_at TIMESTAMP NULL COMMENT '解决时间',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
    FOREIGN KEY (portfolio_id) REFERENCES portfolios(id) ON DELETE CASCADE,
    INDEX idx_event_type (event_type),
    INDEX idx_risk_level (risk_level),
    INDEX idx_status (status)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='风险事件表';

-- 11. 回撤记录表
DROP TABLE IF EXISTS drawdown_records;
CREATE TABLE drawdown_records (
    id INT AUTO_INCREMENT PRIMARY KEY COMMENT '记录ID',
    portfolio_id INT NOT NULL COMMENT '组合ID',
    record_date DATE NOT NULL COMMENT '记录日期',
    equity_assets_value DECIMAL(15,2) NOT NULL COMMENT '权益类资产市值',
    equity_high_value DECIMAL(15,2) NOT NULL COMMENT '权益类资产历史最高值',
    drawdown_percentage DECIMAL(5,4) NOT NULL COMMENT '回撤百分比',
    market_condition VARCHAR(50) COMMENT '市场状况',
    volume_condition VARCHAR(50) COMMENT '成交量状况',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    FOREIGN KEY (portfolio_id) REFERENCES portfolios(id) ON DELETE CASCADE,
    UNIQUE INDEX uk_portfolio_date (portfolio_id, record_date),
    INDEX idx_drawdown_percentage (drawdown_percentage),
    INDEX idx_record_date (record_date)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='回撤记录表';

-- ==================== 系统管理表 ====================

-- 12. 用户表
DROP TABLE IF EXISTS users;
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY COMMENT '用户ID',
    username VARCHAR(50) NOT NULL UNIQUE COMMENT '用户名',
    email VARCHAR(100) NOT NULL UNIQUE COMMENT '邮箱',
    password_hash VARCHAR(255) NOT NULL COMMENT '密码哈希',
    salt VARCHAR(64) NOT NULL COMMENT '密码盐值',
    full_name VARCHAR(100) NOT NULL COMMENT '全名',
    role ENUM('ADMIN', 'USER', 'VIEWER') DEFAULT 'USER' COMMENT '用户角色',
    is_active BOOLEAN DEFAULT TRUE COMMENT '是否激活',
    last_login_at TIMESTAMP NULL COMMENT '最后登录时间',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
    INDEX idx_username (username),
    INDEX idx_email (email),
    INDEX idx_role (role)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='用户表';

-- 13. 操作日志表
DROP TABLE IF EXISTS operation_logs;
CREATE TABLE operation_logs (
    id INT AUTO_INCREMENT PRIMARY KEY COMMENT '日志ID',
    user_id INT NOT NULL COMMENT '用户ID',
    operation_type VARCHAR(50) NOT NULL COMMENT '操作类型',
    operation_target VARCHAR(100) NOT NULL COMMENT '操作目标',
    operation_details JSON COMMENT '操作详情',
    ip_address VARCHAR(45) COMMENT 'IP地址',
    user_agent TEXT COMMENT '用户代理',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '操作时间',
    FOREIGN KEY (user_id) REFERENCES users(id),
    INDEX idx_operation_type (operation_type),
    INDEX idx_created_at (created_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='操作日志表';

-- ==================== 初始化测试数据 ====================

-- 插入ETF数据
INSERT INTO etfs (etf_code, etf_name, asset_class, exchange, description, fund_size, management_fee, listing_date) VALUES
('510330.XSHG', '沪深300ETF', 'A股大盘', 'XSHG', '组合压舱石，大盘价值', 543.21, 0.15, '2012-05-04'),
('159915.XSHE', '创业板ETF', 'A股成长', 'XSHE', '核心进攻点，小盘创新', 128.76, 0.15, '2010-06-01'),
('510500.XSHG', '中证500ETF', 'A股中盘', 'XSHG', '成长性补充，中盘成长', 234.56, 0.20, '2013-02-06'),
('513100.XSHG', '纳指ETF', '全球科技', 'XSHG', '全球科技龙头，分散风险', 89.34, 0.80, '2013-05-13'),
('513500.XSHG', '标普500ETF', '全球宽基', 'XSHG', '美国核心资产，稳定收益', 67.89, 0.80, '2017-10-26'),
('511260.XSHG', '国债ETF', '固定收益', 'XSHG', '组合稳定器与流动性来源', 156.78, 0.15, '2013-03-05');

-- 插入投资组合数据
INSERT INTO portfolios (name, description, initial_capital, annual_investment, quarterly_investment, investment_horizon_years, start_date, current_total_assets, equity_assets_value, cash_balance) VALUES
('进取型传子组合', '为知天命之年的自己构建的长期增长投资组合，计划持有8年以上，最终平稳交予下一代', 300000.00, 30000.00, 7500.00, 8, '2024-01-01', 315680.00, 298560.00, 17120.00);

-- 插入战略配置数据
INSERT INTO strategic_configs (portfolio_id, etf_id, target_weight, tolerance_min, tolerance_max, asset_role, risk_category, effective_date) VALUES
(1, 1, 0.2000, 0.1500, 0.2500, '压舱石', 'MEDIUM', '2024-01-01'),
(1, 2, 0.2000, 0.1400, 0.2600, '进攻点', 'HIGH', '2024-01-01'),
(1, 3, 0.1500, 0.1000, 0.2000, '成长补充', 'MEDIUM', '2024-01-01'),
(1, 4, 0.2000, 0.1400, 0.2600, '全球科技', 'HIGH', '2024-01-01'),
(1, 5, 0.1500, 0.1000, 0.2000, '全球分散', 'MEDIUM', '2024-01-01'),
(1, 6, 0.1000, 0.0700, 0.1300, '稳定器', 'LOW', '2024-01-01');

-- 插入持仓数据
INSERT INTO holdings (portfolio_id, etf_id, quantity, available_quantity, avg_cost, total_cost, market_price, market_value, current_weight, target_weight, weight_deviation, unrealized_pnl, pnl_percentage) VALUES
(1, 1, 11500.0000, 11500.0000, 5.1234, 58919.10, 5.3200, 61180.00, 0.1938, 0.2000, 0.0062, 2260.90, 0.0382),
(1, 2, 4800.0000, 4800.0000, 2.4567, 11792.16, 2.2300, 10704.00, 0.0339, 0.2000, 0.1661, -1088.16, -0.0923),
(1, 3, 5200.0000, 5200.0000, 6.7890, 35302.80, 7.1500, 37180.00, 0.1178, 0.1500, 0.0322, 1877.20, 0.0532),
(1, 4, 6800.0000, 6800.0000, 1.6789, 11416.52, 1.7800, 12104.00, 0.0383, 0.2000, 0.1617, 687.48, 0.0602),
(1, 5, 4500.0000, 4500.0000, 5.8901, 26505.45, 6.2300, 28035.00, 0.0888, 0.1500, 0.0612, 1529.55, 0.0577),
(1, 6, 17120.0000, 17120.0000, 1.0000, 17120.00, 1.0000, 17120.00, 0.0542, 0.1000, 0.0458, 0.00, 0.0000);

-- 插入再平衡规则
INSERT INTO rebalancing_rules (portfolio_id, rule_type, rule_name, description, trigger_condition) VALUES
(1, 'THRESHOLD', '阈值再平衡', '当持仓权重偏离目标权重超过容忍区间时触发', '{"tolerance_factor": 1.0}'),
(1, 'QUARTERLY', '季度再平衡', '每季度第一个交易日执行', '{"month_offset": 0, "day_of_month": 1}'),
(1, 'ANNUAL', '年度再平衡', '每年1月第一个交易日执行', '{"month": 1, "day_of_month": 1}');

-- 插入网格策略数据
INSERT INTO grid_strategies (portfolio_id, etf_id, strategy_name, status, grid_params, total_grid_capital, used_capital, available_capital, start_date) VALUES
(1, 2, '创业板ETF网格策略', 'ACTIVE', '{"price_range": 0.15, "grid_count": 7, "grid_amount": 1500, "current_price": 2.23, "upper_limit": 2.5645, "lower_limit": 1.8955}', 15000.00, 6000.00, 9000.00, '2024-03-01');

-- 插入回撤记录数据
INSERT INTO drawdown_records (portfolio_id, record_date, equity_assets_value, equity_high_value, drawdown_percentage, market_condition) VALUES
(1, '2024-05-20', 298560.00, 320000.00, 0.0670, 'NORMAL'),
(1, '2024-05-21', 295420.00, 320000.00, 0.0770, 'NORMAL'),
(1, '2024-05-22', 298560.00, 320000.00, 0.0670, 'NORMAL');

-- 插入风险事件数据
INSERT INTO risk_events (portfolio_id, event_type, risk_level, trigger_condition, event_description, required_action) VALUES
(1, 'DRAWDOWN_WARNING', 'YELLOW', '回撤率达到7.7%', '组合回撤达到警戒水平，触发黄色预警', '密切监控，准备调整仓位');

-- 插入用户数据
INSERT INTO users (username, email, password_hash, salt, full_name, role) VALUES
('admin', 'admin@maquant.com', '$2b$12$EixZaYbB.rK4fl8x2q7Meu6Q6D2V5fF5Q5Q5Q5Q5Q5Q5Q5Q5Q', 'somesaltvalue', '系统管理员', 'ADMIN'),
('user', 'user@maquant.com', '$2b$12$EixZaYbB.rK4fl8x2q7Meu6Q6D2V5fF5Q5Q5Q5Q5Q5Q5Q5Q5Q', 'othersaltvalue', '普通用户', 'USER');

-- 完成提示
SELECT 'MAQuant 数据库初始化完成!' as message;

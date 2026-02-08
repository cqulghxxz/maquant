-- MAQuant 数据库初始化脚本
-- 版本: 1.0
-- 创建时间: 2024-01-01

-- 创建数据库用户（如果不存在）
CREATE USER IF NOT EXISTS 'maquant'@'%' IDENTIFIED BY 'maquant@lgh740729';

-- 授予权限
GRANT ALL PRIVILEGES ON maquant.* TO 'maquant'@'%';
GRANT SELECT, INSERT, UPDATE, DELETE ON maquant.* TO 'maquant'@'%';
FLUSH PRIVILEGES;

-- 切换到 maquant 数据库
USE maquant;

-- 创建用户表
CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    display_name VARCHAR(100),
    email VARCHAR(100),
    role ENUM('admin', 'user') DEFAULT 'user',
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- 创建战略ETF配置表
CREATE TABLE IF NOT EXISTS strategic_etfs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    code VARCHAR(20) UNIQUE NOT NULL COMMENT 'ETF代码',
    name VARCHAR(100) NOT NULL COMMENT 'ETF名称',
    category VARCHAR(50) COMMENT '资产类别',
    target_weight DECIMAL(5,4) NOT NULL COMMENT '目标权重',
    min_weight DECIMAL(5,4) NOT NULL COMMENT '最小权重',
    max_weight DECIMAL(5,4) NOT NULL COMMENT '最大权重',
    description TEXT COMMENT '说明',
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- 创建持仓表
CREATE TABLE IF NOT EXISTS holdings (
    id INT AUTO_INCREMENT PRIMARY KEY,
    etf_code VARCHAR(20) NOT NULL,
    quantity DECIMAL(15,2) NOT NULL COMMENT '持有数量',
    cost_price DECIMAL(10,4) COMMENT '成本价',
    market_value DECIMAL(15,2) COMMENT '市值',
    current_weight DECIMAL(5,4) COMMENT '当前权重',
    last_price DECIMAL(10,4) COMMENT '最新价格',
    last_price_update TIMESTAMP NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (etf_code) REFERENCES strategic_etfs(code)
);

-- 创建交易记录表
CREATE TABLE IF NOT EXISTS trade_records (
    id INT AUTO_INCREMENT PRIMARY KEY,
    etf_code VARCHAR(20) NOT NULL,
    operation ENUM('BUY', 'SELL') NOT NULL,
    quantity DECIMAL(15,2) NOT NULL,
    price DECIMAL(10,4) NOT NULL,
    amount DECIMAL(15,2) NOT NULL,
    trade_date DATE NOT NULL,
    trade_type ENUM('REBALANCE', 'GRID', 'MANUAL') DEFAULT 'MANUAL',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (etf_code) REFERENCES strategic_etfs(code)
);

-- 创建网格策略表
CREATE TABLE IF NOT EXISTS grid_strategies (
    id INT AUTO_INCREMENT PRIMARY KEY,
    etf_code VARCHAR(20) NOT NULL,
    strategy_name VARCHAR(100) NOT NULL,
    status ENUM('ACTIVE', 'PAUSED', 'STOPPED') DEFAULT 'ACTIVE',
    grid_params JSON NOT NULL COMMENT '网格参数',
    total_capital DECIMAL(15,2) NOT NULL,
    available_capital DECIMAL(15,2) NOT NULL,
    start_date DATE NOT NULL,
    end_date DATE NULL,
    total_profit DECIMAL(15,2) DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (etf_code) REFERENCES strategic_etfs(code)
);

-- 插入默认用户（密码：admin123）
INSERT IGNORE INTO users (username, password_hash, display_name, email, role) VALUES
('admin', '$2b$12$LQv3c1yqBWVHrn9ZzWjJ0u8bWjKJZ9X8Y8bWjKJZ9X8Y8bWjKJZ9X8Y', '系统管理员', 'admin@maquant.com', 'admin');

-- 插入战略ETF配置数据
INSERT IGNORE INTO strategic_etfs (code, name, category, target_weight, min_weight, max_weight, description) VALUES
('510330.XSHG', '沪深300ETF', '大盘价值', 0.3000, 0.2500, 0.3500, '组合压舱石，大盘价值'),
('159915.XSHE', '创业板ETF', '小盘创新', 0.2000, 0.1400, 0.2600, '核心进攻点，小盘创新'),
('510500.XSHG', '中证500ETF', '中盘成长', 0.1500, 0.1000, 0.2000, '成长性补充，中盘成长'),
('513100.XSHG', '纳指ETF', '全球科技', 0.1500, 0.0900, 0.2100, '全球科技龙头，分散风险'),
('159920.XSHE', '恒生ETF', '离岸中国', 0.1000, 0.0500, 0.1500, '离岸中国，估值洼地'),
('511260.XSHG', '国债ETF/现金', '固收现金', 0.1000, 0.0500, 0.1500, '流动性管理，风险对冲');

-- 创建索引
CREATE INDEX idx_holdings_etf_code ON holdings(etf_code);
CREATE INDEX idx_trade_records_date ON trade_records(trade_date);
CREATE INDEX idx_trade_records_etf ON trade_records(etf_code);
CREATE INDEX idx_grid_strategies_status ON grid_strategies(status);

-- 完成提示
SELECT 'MAQuant 数据库初始化完成!' as message;
-- MAQuant 战略组合初始化SQL
-- 这个文件现在主要用于开发环境初始化
SELECT '战略组合系统已就绪' AS status;

-- 创建数据库
CREATE DATABASE IF NOT EXISTS maquant CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE maquant;

-- 创建ETF表
CREATE TABLE IF NOT EXISTS etfs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    etf_code VARCHAR(20) NOT NULL UNIQUE,
    etf_name VARCHAR(100) NOT NULL,
    asset_class VARCHAR(50) NOT NULL,
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- 创建投资组合表
CREATE TABLE IF NOT EXISTS portfolios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    description TEXT,
    current_value DECIMAL(15,2) DEFAULT 0.00,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- 创建持仓表
CREATE TABLE IF NOT EXISTS holdings (
    id INT AUTO_INCREMENT PRIMARY KEY,
    portfolio_id INT NOT NULL,
    etf_id INT NOT NULL,
    quantity INT NOT NULL,
    avg_cost DECIMAL(10,4) NOT NULL,
    market_value DECIMAL(15,2) NOT NULL,
    current_weight DECIMAL(5,4) DEFAULT 0.0000,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (portfolio_id) REFERENCES portfolios(id),
    FOREIGN KEY (etf_id) REFERENCES etfs(id)
);

-- 插入ETF数据
INSERT IGNORE INTO etfs (etf_code, etf_name, asset_class, description) VALUES
('159915.XSHE', '创业板ETF', 'A股成长', '跟踪创业板指数，代表中国创新型成长企业'),
('159920.XSHE', '恒生ETF', '离岸中国', '跟踪香港恒生指数，代表香港市场优质公司'),
('510500.XSHG', '中证500ETF', 'A股中盘', '跟踪中证500指数，代表中国中型市值公司'),
('511260.XSHG', '国债ETF', '固定收益债券', '跟踪国债指数，低风险固定收益产品'),
('513100.XSHG', '纳指ETF', '全球科技', '跟踪纳斯达克100指数，代表全球科技巨头'),
('510330.XSHG', '沪深300ETF', 'A股大盘', '跟踪沪深300指数，代表中国大盘蓝筹股');

-- 插入投资组合数据
INSERT IGNORE INTO portfolios (id, name, description, current_value) VALUES
(1, '进取型传子组合', '为52岁的您构建的长期增长投资组合，计划持有8年以上，最终平稳交付下一代', 390970.00);

-- 插入持仓数据
INSERT IGNORE INTO holdings (portfolio_id, etf_id, quantity, avg_cost, market_value, current_weight) VALUES
(1, 4, 2950, 101.2000, 298540.00, 0.7636),  -- 国债ETF
(1, 6, 8500, 3.5000, 29750.00, 0.0761),     -- 沪深300ETF
(1, 1, 12000, 1.6500, 19800.00, 0.0506),     -- 创业板ETF
(1, 3, 3200, 5.6000, 17920.00, 0.0458),      -- 中证500ETF
(1, 5, 1200, 12.5000, 15000.00, 0.0384),     -- 纳指ETF
(1, 2, 8300, 1.2000, 9960.00, 0.0255);       -- 恒生ETF

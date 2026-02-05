-- MAQuant数据库初始化脚本（Docker版本）

-- 创建数据库
CREATE DATABASE IF NOT EXISTS `maquant` CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

USE `maquant`;

-- 用户表
CREATE TABLE IF NOT EXISTS `users` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `username` VARCHAR(50) UNIQUE NOT NULL,
    `email` VARCHAR(100) UNIQUE NOT NULL,
    `password_hash` VARCHAR(255) NOT NULL,
    `role` ENUM('admin', 'user') DEFAULT 'user',
    `created_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    `updated_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    `last_login` TIMESTAMP NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 资产配置表
CREATE TABLE IF NOT EXISTS `asset_configs` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `code` VARCHAR(20) UNIQUE NOT NULL COMMENT 'ETF代码',
    `name` VARCHAR(100) NOT NULL COMMENT '资产名称',
    `target_weight` DECIMAL(5,4) NOT NULL COMMENT '目标权重',
    `min_weight` DECIMAL(5,4) NOT NULL COMMENT '最小权重',
    `max_weight` DECIMAL(5,4) NOT NULL COMMENT '最大权重',
    `category` VARCHAR(50) NOT NULL COMMENT '资产类别',
    `description` TEXT COMMENT '角色与说明',
    `created_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    `updated_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 投资组合表
CREATE TABLE IF NOT EXISTS `portfolios` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `user_id` INT NOT NULL,
    `name` VARCHAR(100) NOT NULL COMMENT '组合名称',
    `total_assets` DECIMAL(15,2) DEFAULT 0 COMMENT '总资产',
    `cash_balance` DECIMAL(15,2) DEFAULT 0 COMMENT '现金余额',
    `investment_amount` DECIMAL(15,2) DEFAULT 0 COMMENT '当期投入资金',
    `next_rebalance_date` DATE COMMENT '下次再平衡日期',
    `created_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    `updated_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (`user_id`) REFERENCES `users`(`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 持仓表
CREATE TABLE IF NOT EXISTS `holdings` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `portfolio_id` INT NOT NULL,
    `code` VARCHAR(20) NOT NULL COMMENT 'ETF代码',
    `quantity` INT NOT NULL DEFAULT 0 COMMENT '持仓数量',
    `price` DECIMAL(10,4) NOT NULL DEFAULT 0 COMMENT '当前价格',
    `market_value` DECIMAL(15,2) NOT NULL DEFAULT 0 COMMENT '市值',
    `created_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    `updated_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (`portfolio_id`) REFERENCES `portfolios`(`id`) ON DELETE CASCADE,
    FOREIGN KEY (`code`) REFERENCES `asset_configs`(`code`) ON DELETE CASCADE,
    INDEX `idx_portfolio_code` (`portfolio_id`, `code`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 交易记录表
CREATE TABLE IF NOT EXISTS `trade_records` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `portfolio_id` INT NOT NULL,
    `code` VARCHAR(20) NOT NULL COMMENT 'ETF代码',
    `name` VARCHAR(100) NOT NULL COMMENT '资产名称',
    `operation` ENUM('buy', 'sell') NOT NULL COMMENT '操作类型',
    `quantity` INT NOT NULL COMMENT '数量',
    `price` DECIMAL(10,4) NOT NULL COMMENT '价格',
    `amount` DECIMAL(15,2) NOT NULL COMMENT '金额',
    `trade_type` ENUM('rebalance', 'grid', 'annual', 'manual') NOT NULL COMMENT '交易类型',
    `date` DATE NOT NULL COMMENT '交易日期',
    `created_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (`portfolio_id`) REFERENCES `portfolios`(`id`) ON DELETE CASCADE,
    INDEX `idx_portfolio_date` (`portfolio_id`, `date`),
    INDEX `idx_code` (`code`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 网格策略表
CREATE TABLE IF NOT EXISTS `grid_strategies` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `portfolio_id` INT NOT NULL,
    `target_etf` VARCHAR(20) NOT NULL COMMENT '网格标的ETF',
    `grid_levels` INT NOT NULL DEFAULT 7 COMMENT '网格层级数',
    `price_range` DECIMAL(5,2) NOT NULL DEFAULT 15 COMMENT '价格区间百分比',
    `per_grid_amount` DECIMAL(10,2) NOT NULL DEFAULT 1500 COMMENT '每格金额',
    `current_grid` INT NOT NULL DEFAULT 0 COMMENT '当前网格层级',
    `status` ENUM('running', 'broken', 'pending') DEFAULT 'pending' COMMENT '网格状态',
    `start_date` DATE NOT NULL COMMENT '开始日期',
    `total_profit` DECIMAL(15,2) DEFAULT 0 COMMENT '累计收益',
    `created_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    `updated_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (`portfolio_id`) REFERENCES `portfolios`(`id`) ON DELETE CASCADE,
    FOREIGN KEY (`target_etf`) REFERENCES `asset_configs`(`code`) ON DELETE CASCADE,
    UNIQUE KEY `uniq_portfolio_etf` (`portfolio_id`, `target_etf`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 系统配置表
CREATE TABLE IF NOT EXISTS `system_configs` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `config_key` VARCHAR(50) UNIQUE NOT NULL COMMENT '配置键',
    `config_value` TEXT NOT NULL COMMENT '配置值',
    `description` TEXT COMMENT '配置说明',
    `created_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    `updated_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 插入默认资产配置数据（基于投资宪法）
INSERT IGNORE INTO `asset_configs` (`code`, `name`, `target_weight`, `min_weight`, `max_weight`, `category`, `description`) VALUES
('510330.XSHG', '沪深300ETF', 0.3000, 0.2500, 0.3500, '大盘价值', '组合压舱石，大盘价值'),
('159915.XSHE', '创业板ETF', 0.2000, 0.1400, 0.2600, '小盘创新', '核心进攻点，小盘创新'),
('510500.XSHG', '中证500ETF', 0.1500, 0.1000, 0.2000, '中盘成长', '成长性补充，中盘成长'),
('513100.XSHG', '纳指ETF', 0.1500, 0.0900, 0.2100, '全球科技', '全球科技龙头，分散风险'),
('159920.XSHE', '恒生ETF', 0.1000, 0.0500, 0.1500, '离岸中国', '离岸中国，估值洼地'),
('511260.XSHG', '国债ETF/现金', 0.1000, 0.0700, 0.1300, '稳定器', '组合稳定器与流动性来源');

-- 插入默认用户
INSERT IGNORE INTO `users` (`username`, `email`, `password_hash`, `role`) VALUES
('admin', 'admin@maquant.com', '$2b$12$examplehash', 'admin');

-- 插入默认投资组合
INSERT IGNORE INTO `portfolios` (`user_id`, `name`, `total_assets`, `cash_balance`, `investment_amount`, `next_rebalance_date`) VALUES
(1, '进取型传子组合', 300000.00, 30000.00, 7500.00, DATE_ADD(CURDATE(), INTERVAL 30 DAY));

-- 插入系统配置
INSERT IGNORE INTO `system_configs` (`config_key`, `config_value`, `description`) VALUES
('initial_capital', '300000', '初始资金'),
('annual_investment', '30000', '年度定投金额'),
('quarterly_investment', '7500', '季度定投金额'),
('investment_duration', '8', '投资期限（年）'),
('grid_max_ratio', '5', '网格最大比例（%）');

-- 创建视图：持仓详情视图
CREATE OR REPLACE VIEW `holding_details` AS
SELECT 
    h.*,
    ac.name as asset_name,
    ac.target_weight,
    ac.min_weight,
    ac.max_weight,
    ac.category,
    (h.market_value / p.total_assets) as current_weight,
    ((h.market_value / p.total_assets) - ac.target_weight) * 100 as deviation
FROM `holdings` h
JOIN `asset_configs` ac ON h.code = ac.code
JOIN `portfolios` p ON h.portfolio_id = p.id;

-- 创建视图：交易统计视图
CREATE OR REPLACE VIEW `trade_statistics` AS
SELECT 
    portfolio_id,
    COUNT(*) as total_trades,
    SUM(amount) as total_amount,
    SUM(CASE WHEN operation = 'buy' THEN amount ELSE 0 END) as total_buy,
    SUM(CASE WHEN operation = 'sell' THEN amount ELSE 0 END) as total_sell,
    (SUM(CASE WHEN operation = 'sell' THEN amount ELSE 0 END) - 
     SUM(CASE WHEN operation = 'buy' THEN amount ELSE 0 END)) as total_profit
FROM `trade_records`
GROUP BY portfolio_id;

COMMIT;
-- 交易记录初始化脚本

-- 2025-10-09 交易记录
INSERT INTO trades (portfolio_id, etf_id, trade_time, trade_type, trade_price, trade_quantity, trade_amount, trade_fee, trade_status, trade_source) VALUES
-- 卖出记录
(1, (SELECT id FROM etfs WHERE etf_code = '515030.XSHG'), '2025-10-09 15:00:00', 'SELL', 1.925, 8000, 15400, 5, 'FILLED', 'MANUAL'),
(1, (SELECT id FROM etfs WHERE etf_code = '159928.XSHE'), '2025-10-09 15:00:00', 'SELL', 0.833, 26000, 21658, 5, 'FILLED', 'MANUAL'),
(1, (SELECT id FROM etfs WHERE etf_code = '159995.XSHE'), '2025-10-09 15:00:00', 'SELL', 1.945, 6300, 12253.5, 5, 'FILLED', 'MANUAL'),
-- 买入记录
(1, (SELECT id FROM etfs WHERE etf_code = '510330.XSHG'), '2025-10-09 15:00:00', 'BUY', 4.831, 2000, 9662, 5, 'FILLED', 'MANUAL'),
(1, (SELECT id FROM etfs WHERE etf_code = '159915.XSHE'), '2025-10-09 15:00:00', 'BUY', 3.2292, 13800, 44563.5, 6.68, 'FILLED', 'MANUAL'),
(1, (SELECT id FROM etfs WHERE etf_code = '510500.XSHG'), '2025-10-09 15:00:00', 'BUY', 7.556, 1900, 14356.4, 5, 'FILLED', 'MANUAL'),
(1, (SELECT id FROM etfs WHERE etf_code = '511260.XSHG'), '2025-10-09 15:00:00', 'BUY', 134.404, 100, 13440.4, 0.67, 'FILLED', 'MANUAL'),
(1, (SELECT id FROM etfs WHERE etf_code = '513100.XSHG'), '2025-10-09 15:00:00', 'BUY', 1.844, 24600, 45362.4, 6.8, 'FILLED', 'MANUAL'),
(1, (SELECT id FROM etfs WHERE etf_code = '159920.XSHE'), '2025-10-09 15:00:00', 'BUY', 1.644, 18000, 29592, 5, 'FILLED', 'MANUAL');

-- 2025-10-23 交易记录
INSERT INTO trades (portfolio_id, etf_id, trade_time, trade_type, trade_price, trade_quantity, trade_amount, trade_fee, trade_status, trade_source) VALUES
(1, (SELECT id FROM etfs WHERE etf_code = '159915.XSHE'), '2025-10-23 15:00:00', 'BUY', 3.007, 1000, 3007, 5, 'FILLED', 'MANUAL');

-- 2025-11-03 交易记录
INSERT INTO trades (portfolio_id, etf_id, trade_time, trade_type, trade_price, trade_quantity, trade_amount, trade_fee, trade_status, trade_source) VALUES
(1, (SELECT id FROM etfs WHERE etf_code = '510500.XSHG'), '2025-11-03 15:00:00', 'BUY', 7.344, 200, 1468.8, 5, 'FILLED', 'MANUAL');

-- 2025-11-21 交易记录
INSERT INTO trades (portfolio_id, etf_id, trade_time, trade_type, trade_price, trade_quantity, trade_amount, trade_fee, trade_status, trade_source) VALUES
(1, (SELECT id FROM etfs WHERE etf_code = '159915.XSHE'), '2025-11-21 15:00:00', 'BUY', 2.96, 500, 1480, 5, 'FILLED', 'MANUAL'),
(1, (SELECT id FROM etfs WHERE etf_code = '510500.XSHG'), '2025-11-21 15:00:00', 'BUY', 7.086, 200, 1417.2, 5, 'FILLED', 'MANUAL');

-- 2025-11-27 交易记录
INSERT INTO trades (portfolio_id, etf_id, trade_time, trade_type, trade_price, trade_quantity, trade_amount, trade_fee, trade_status, trade_source) VALUES
(1, (SELECT id FROM etfs WHERE etf_code = '159915.XSHE'), '2025-11-27 15:00:00', 'SELL', 3.069, 500, 1534.5, 5, 'FILLED', 'MANUAL');

-- 2025-12-08 交易记录
INSERT INTO trades (portfolio_id, etf_id, trade_time, trade_type, trade_price, trade_quantity, trade_amount, trade_fee, trade_status, trade_source) VALUES
(1, (SELECT id FROM etfs WHERE etf_code = '159915.XSHE'), '2025-12-08 15:00:00', 'SELL', 3.121, 500, 1560.5, 5, 'FILLED', 'MANUAL'),
(1, (SELECT id FROM etfs WHERE etf_code = '510500.XSHG'), '2025-12-08 15:00:00', 'SELL', 7.282, 200, 1456.4, 5, 'FILLED', 'MANUAL');

-- 2025-12-09 交易记录
INSERT INTO trades (portfolio_id, etf_id, trade_time, trade_type, trade_price, trade_quantity, trade_amount, trade_fee, trade_status, trade_source) VALUES
(1, (SELECT id FROM etfs WHERE etf_code = '159915.XSHE'), '2025-12-09 15:00:00', 'SELL', 3.204, 500, 1602, 5, 'FILLED', 'MANUAL'),
(1, (SELECT id FROM etfs WHERE etf_code = '510500.XSHG'), '2025-12-09 15:00:00', 'SELL', 7.277, 200, 1455.4, 5, 'FILLED', 'MANUAL');

-- 2025-12-29 交易记录
INSERT INTO trades (portfolio_id, etf_id, trade_time, trade_type, trade_price, trade_quantity, trade_amount, trade_fee, trade_status, trade_source) VALUES
(1, (SELECT id FROM etfs WHERE etf_code = '588000.XSHG'), '2025-12-29 15:00:00', 'BUY', 1.43, 4000, 5720, 5, 'FILLED', 'MANUAL');

-- 2025-12-30 交易记录
INSERT INTO trades (portfolio_id, etf_id, trade_time, trade_type, trade_price, trade_quantity, trade_amount, trade_fee, trade_status, trade_source) VALUES
(1, (SELECT id FROM etfs WHERE etf_code = '588000.XSHG'), '2025-12-30 15:00:00', 'SELL', 1.434, 4000, 5736, 5, 'FILLED', 'MANUAL');

-- 2025-12-31 交易记录
INSERT INTO trades (portfolio_id, etf_id, trade_time, trade_type, trade_price, trade_quantity, trade_amount, trade_fee, trade_status, trade_source) VALUES
(1, (SELECT id FROM etfs WHERE etf_code = '159920.XSHE'), '2025-12-31 15:00:00', 'BUY', 1.564, 1700, 2658.8, 5, 'FILLED', 'MANUAL'),
(1, (SELECT id FROM etfs WHERE etf_code = '159915.XSHE'), '2025-12-31 15:00:00', 'BUY', 3.213, 700, 2249.1, 5, 'FILLED', 'MANUAL'),
(1, (SELECT id FROM etfs WHERE etf_code = '510330.XSHG'), '2025-12-31 15:00:00', 'BUY', 4.817, 600, 2890.2, 5, 'FILLED', 'MANUAL');

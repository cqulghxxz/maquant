-- 交易记录初始化脚本（2025-12-31 至 2026-05-22）

-- 2025-12-31 交易记录
INSERT INTO trades (portfolio_id, etf_id, trade_time, trade_type, trade_price, trade_quantity, trade_amount, trade_fee, trade_status, trade_source) VALUES
(1, (SELECT id FROM etfs WHERE etf_code = '513100.XSHG'), '2025-12-31 15:00:00', 'SELL', 1.902, 300, 570.6, 5, 'FILLED', 'MANUAL'),
(1, (SELECT id FROM etfs WHERE etf_code = '510500.XSHG'), '2025-12-31 15:00:00', 'BUY', 7.566, 200, 1513.2, 5, 'FILLED', 'MANUAL');

-- 2026-01-07 交易记录
INSERT INTO trades (portfolio_id, etf_id, trade_time, trade_type, trade_price, trade_quantity, trade_amount, trade_fee, trade_status, trade_source) VALUES
(1, (SELECT id FROM etfs WHERE etf_code = '159920.XSHE'), '2026-01-07 15:00:00', 'BUY', 1.599, 1000, 1599, 5, 'FILLED', 'MANUAL');

-- 2026-01-08 交易记录
INSERT INTO trades (portfolio_id, etf_id, trade_time, trade_type, trade_price, trade_quantity, trade_amount, trade_fee, trade_status, trade_source) VALUES
(1, (SELECT id FROM etfs WHERE etf_code = '159915.XSHE'), '2026-01-08 15:00:00', 'BUY', 3.275, 500, 1637.5, 5, 'FILLED', 'MANUAL');

-- 2026-01-13 交易记录
INSERT INTO trades (portfolio_id, etf_id, trade_time, trade_type, trade_price, trade_quantity, trade_amount, trade_fee, trade_status, trade_source) VALUES
(1, (SELECT id FROM etfs WHERE etf_code = '159915.XSHE'), '2026-01-13 15:00:00', 'SELL', 3.395, 500, 1697.5, 5, 'FILLED', 'MANUAL');

-- 2026-01-20 交易记录
INSERT INTO trades (portfolio_id, etf_id, trade_time, trade_type, trade_price, trade_quantity, trade_amount, trade_fee, trade_status, trade_source) VALUES
(1, (SELECT id FROM etfs WHERE etf_code = '159915.XSHE'), '2026-01-20 15:00:00', 'BUY', 3.275, 500, 1637.5, 5, 'FILLED', 'MANUAL');

-- 2026-01-20 500ETF股息入账
INSERT INTO cash_flows (portfolio_id, etf_id, cash_flow_time, cash_flow_type, amount, remarks) VALUES
(1, (SELECT id FROM etfs WHERE etf_code = '510500.XSHG'), '2026-01-20 15:00:00', 'DIVIDEND_INCOME', 378.2, '股息入账');

-- 2026-01-28 交易记录
INSERT INTO trades (portfolio_id, etf_id, trade_time, trade_type, trade_price, trade_quantity, trade_amount, trade_fee, trade_status, trade_source) VALUES
(1, (SELECT id FROM etfs WHERE etf_code = '159920.XSHE'), '2026-01-28 15:00:00', 'SELL', 1.667, 1000, 1667, 5, 'FILLED', 'MANUAL');

-- 2026-01-30 交易记录
INSERT INTO trades (portfolio_id, etf_id, trade_time, trade_type, trade_price, trade_quantity, trade_amount, trade_fee, trade_status, trade_source) VALUES
(1, (SELECT id FROM etfs WHERE etf_code = '159915.XSHE'), '2026-01-30 15:00:00', 'SELL', 3.338, 500, 1669, 5, 'FILLED', 'MANUAL');

-- 2026-02-02 交易记录
INSERT INTO trades (portfolio_id, etf_id, trade_time, trade_type, trade_price, trade_quantity, trade_amount, trade_fee, trade_status, trade_source) VALUES
(1, (SELECT id FROM etfs WHERE etf_code = '513100.XSHG'), '2026-02-02 15:00:00', 'BUY', 1.864, 1000, 1864, 5, 'FILLED', 'MANUAL'),
(1, (SELECT id FROM etfs WHERE etf_code = '510330.XSHG'), '2026-02-02 15:00:00', 'BUY', 4.894, 300, 1468.2, 5, 'FILLED', 'MANUAL');

-- 2026-03-02 交易记录
INSERT INTO trades (portfolio_id, etf_id, trade_time, trade_type, trade_price, trade_quantity, trade_amount, trade_fee, trade_status, trade_source) VALUES
(1, (SELECT id FROM etfs WHERE etf_code = '513100.XSHG'), '2026-03-02 15:00:00', 'BUY', 1.804, 1000, 1804, 5, 'FILLED', 'MANUAL');

-- 2026-03-23 交易记录
INSERT INTO trades (portfolio_id, etf_id, trade_time, trade_type, trade_price, trade_quantity, trade_amount, trade_fee, trade_status, trade_source) VALUES
(1, (SELECT id FROM etfs WHERE etf_code = '513100.XSHG'), '2026-03-23 15:00:00', 'BUY', 1.725, 1000, 1725, 5, 'FILLED', 'MANUAL'),
(1, (SELECT id FROM etfs WHERE etf_code = '510330.XSHG'), '2026-03-23 15:00:00', 'BUY', 4.694, 300, 1408.2, 5, 'FILLED', 'MANUAL'),
(1, (SELECT id FROM etfs WHERE etf_code = '513100.XSHG'), '2026-03-23 15:00:00', 'BUY', 1.665, 1000, 1665, 5, 'FILLED', 'MANUAL');

-- 2026-03-24 交易记录
INSERT INTO trades (portfolio_id, etf_id, trade_time, trade_type, trade_price, trade_quantity, trade_amount, trade_fee, trade_status, trade_source) VALUES
(1, (SELECT id FROM etfs WHERE etf_code = '513100.XSHG'), '2026-03-24 15:00:00', 'SELL', 1.725, 1000, 1725, 5, 'FILLED', 'MANUAL');

-- 2026-03-27 十年国债股息入账
INSERT INTO cash_flows (portfolio_id, etf_id, cash_flow_time, cash_flow_type, amount, remarks) VALUES
(1, (SELECT id FROM etfs WHERE etf_code = '511260.XSHG'), '2026-03-27 15:00:00', 'DIVIDEND_INCOME', 134.22, '股息入账');

-- 2026-04-01 交易记录
INSERT INTO trades (portfolio_id, etf_id, trade_time, trade_type, trade_price, trade_quantity, trade_amount, trade_fee, trade_status, trade_source) VALUES
(1, (SELECT id FROM etfs WHERE etf_code = '159920.XSHE'), '2026-04-01 15:00:00', 'BUY', 1.506, 1000, 1506, 5, 'FILLED', 'MANUAL');

-- 2026-04-02 交易记录
INSERT INTO trades (portfolio_id, etf_id, trade_time, trade_type, trade_price, trade_quantity, trade_amount, trade_fee, trade_status, trade_source) VALUES
(1, (SELECT id FROM etfs WHERE etf_code = '159915.XSHE'), '2026-04-02 15:00:00', 'BUY', 3.169, 500, 1584.5, 5, 'FILLED', 'MANUAL');

-- 2026-04-03 交易记录
INSERT INTO trades (portfolio_id, etf_id, trade_time, trade_type, trade_price, trade_quantity, trade_amount, trade_fee, trade_status, trade_source) VALUES
(1, (SELECT id FROM etfs WHERE etf_code = '510330.XSHG'), '2026-04-03 15:00:00', 'BUY', 4.631, 400, 1852.4, 5, 'FILLED', 'MANUAL');

-- 2026-04-08 交易记录
INSERT INTO trades (portfolio_id, etf_id, trade_time, trade_type, trade_price, trade_quantity, trade_amount, trade_fee, trade_status, trade_source) VALUES
(1, (SELECT id FROM etfs WHERE etf_code = '159915.XSHE'), '2026-04-08 15:00:00', 'SELL', 3.289, 500, 1644.5, 5, 'FILLED', 'MANUAL');

-- 2026-04-10 交易记录
INSERT INTO trades (portfolio_id, etf_id, trade_time, trade_type, trade_price, trade_quantity, trade_amount, trade_fee, trade_status, trade_source) VALUES
(1, (SELECT id FROM etfs WHERE etf_code = '510330.XSHG'), '2026-04-10 15:00:00', 'SELL', 4.831, 400, 1932.4, 5, 'FILLED', 'MANUAL');

-- 2026-04-24 交易记录
INSERT INTO trades (portfolio_id, etf_id, trade_time, trade_type, trade_price, trade_quantity, trade_amount, trade_fee, trade_status, trade_source) VALUES
(1, (SELECT id FROM etfs WHERE etf_code = '510330.XSHG'), '2026-04-24 15:00:00', 'BUY', 4.95, 600, 2970, 5, 'FILLED', 'MANUAL'),
(1, (SELECT id FROM etfs WHERE etf_code = '159920.XSHE'), '2026-04-24 15:00:00', 'BUY', 1.531, 1200, 1837.2, 5, 'FILLED', 'MANUAL');

-- 2026-05-06 交易记录（大规模调仓）
INSERT INTO trades (portfolio_id, etf_id, trade_time, trade_type, trade_price, trade_quantity, trade_amount, trade_fee, trade_status, trade_source) VALUES
(1, (SELECT id FROM etfs WHERE etf_code = '159920.XSHE'), '2026-05-06 15:00:00', 'SELL', 1.536, 21900, 33638.4, 5.05, 'FILLED', 'MANUAL'),
(1, (SELECT id FROM etfs WHERE etf_code = '159915.XSHE'), '2026-05-06 15:00:00', 'SELL', 3.765, 500, 1882.5, 5, 'FILLED', 'MANUAL'),
(1, (SELECT id FROM etfs WHERE etf_code = '510330.XSHG'), '2026-05-06 15:00:00', 'SELL', 5.0645, 6600, 33425.6, 5.01, 'FILLED', 'MANUAL'),
(1, (SELECT id FROM etfs WHERE etf_code = '513500.XSHG'), '2026-05-06 15:00:00', 'BUY', 2.455, 10700, 26268.5, 5, 'FILLED', 'MANUAL'),
(1, (SELECT id FROM etfs WHERE etf_code = '513100.XSHG'), '2026-05-06 15:00:00', 'BUY', 2.011, 7800, 15685.8, 5, 'FILLED', 'MANUAL'),
(1, (SELECT id FROM etfs WHERE etf_code = '513500.XSHG'), '2026-05-06 15:00:00', 'BUY', 2.452, 10600, 25991.2, 5, 'FILLED', 'MANUAL');

-- 2026-05-19 交易记录
INSERT INTO trades (portfolio_id, etf_id, trade_time, trade_type, trade_price, trade_quantity, trade_amount, trade_fee, trade_status, trade_source) VALUES
(1, (SELECT id FROM etfs WHERE etf_code = '159915.XSHE'), '2026-05-19 15:00:00', 'BUY', 3.846, 500, 1923, 5, 'FILLED', 'MANUAL');

-- 2026-05-20 交易记录
INSERT INTO trades (portfolio_id, etf_id, trade_time, trade_type, trade_price, trade_quantity, trade_amount, trade_fee, trade_status, trade_source) VALUES
(1, (SELECT id FROM etfs WHERE etf_code = '513100.XSHG'), '2026-05-20 15:00:00', 'BUY', 2.034, 800, 1627.2, 5, 'FILLED', 'MANUAL');

-- 2026-05-22 交易记录
INSERT INTO trades (portfolio_id, etf_id, trade_time, trade_type, trade_price, trade_quantity, trade_amount, trade_fee, trade_status, trade_source) VALUES
(1, (SELECT id FROM etfs WHERE etf_code = '513100.XSHG'), '2026-05-22 15:00:00', 'SELL', 2.134, 800, 1707.2, 5, 'FILLED', 'MANUAL');
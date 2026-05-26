-- 银行转账记录初始化脚本

-- 2025-10-09 证券转银行
INSERT INTO cash_flows (portfolio_id, etf_id, cash_flow_time, cash_flow_type, amount, remarks) VALUES
(1, NULL, '2025-10-09 10:08:52', 'OTHER_EXPENSE', -10000.73, '证券转银行-中国银行');

-- 2025-10-10 证券转银行
INSERT INTO cash_flows (portfolio_id, etf_id, cash_flow_time, cash_flow_type, amount, remarks) VALUES
(1, NULL, '2025-10-10 09:10:03', 'OTHER_EXPENSE', -10001.65, '证券转银行-中国银行');

-- 2025-10-13 证券转银行
INSERT INTO cash_flows (portfolio_id, etf_id, cash_flow_time, cash_flow_type, amount, remarks) VALUES
(1, NULL, '2025-10-13 09:04:02', 'OTHER_EXPENSE', -4644.00, '证券转银行-中国银行');

-- 2025-11-04 银行转证券
INSERT INTO cash_flows (portfolio_id, etf_id, cash_flow_time, cash_flow_type, amount, remarks) VALUES
(1, NULL, '2025-11-04 10:14:28', 'OTHER_INCOME', 7500.00, '银行转证券-中国银行');

-- 2025-12-09 证券转银行
INSERT INTO cash_flows (portfolio_id, etf_id, cash_flow_time, cash_flow_type, amount, remarks) VALUES
(1, NULL, '2025-12-09 10:29:51', 'OTHER_EXPENSE', -10000.40, '证券转银行-中国银行');

-- 2025-12-10 银行转证券（两笔）
INSERT INTO cash_flows (portfolio_id, etf_id, cash_flow_time, cash_flow_type, amount, remarks) VALUES
(1, NULL, '2025-12-10 08:16:24', 'OTHER_INCOME', 2500.40, '银行转证券-中国银行'),
(1, NULL, '2025-12-10 11:16:34', 'OTHER_INCOME', 7500.00, '银行转证券-中国银行');

-- 2025-12-18 证券转银行
INSERT INTO cash_flows (portfolio_id, etf_id, cash_flow_time, cash_flow_type, amount, remarks) VALUES
(1, NULL, '2025-12-18 09:52:28', 'OTHER_EXPENSE', -7500.00, '证券转银行-中国银行');

-- 2025-12-31 银行转证券
INSERT INTO cash_flows (portfolio_id, etf_id, cash_flow_time, cash_flow_type, amount, remarks) VALUES
(1, NULL, '2025-12-31 08:09:36', 'OTHER_INCOME', 7500.00, '银行转证券-中国银行');

-- 2026-01-08 银行转证券
INSERT INTO cash_flows (portfolio_id, etf_id, cash_flow_time, cash_flow_type, amount, remarks) VALUES
(1, NULL, '2026-01-08 14:21:43', 'OTHER_INCOME', 1000.00, '银行转证券-中国银行');

-- 2026-01-14 证券转银行
INSERT INTO cash_flows (portfolio_id, etf_id, cash_flow_time, cash_flow_type, amount, remarks) VALUES
(1, NULL, '2026-01-14 10:48:36', 'OTHER_EXPENSE', -1000.00, '证券转银行-中国银行');

-- 2026-02-02 银行转证券（两笔）
INSERT INTO cash_flows (portfolio_id, etf_id, cash_flow_time, cash_flow_type, amount, remarks) VALUES
(1, NULL, '2026-02-02 10:52:58', 'OTHER_INCOME', 500.00, '银行转证券-中国银行'),
(1, NULL, '2026-02-02 14:06:24', 'OTHER_INCOME', 7000.00, '银行转证券-中国银行');

-- 2026-02-05 证券转银行
INSERT INTO cash_flows (portfolio_id, etf_id, cash_flow_time, cash_flow_type, amount, remarks) VALUES
(1, NULL, '2026-02-05 09:00:43', 'OTHER_EXPENSE', -4500.00, '证券转银行-中国银行');

-- 2026-02-24 证券转银行
INSERT INTO cash_flows (portfolio_id, etf_id, cash_flow_time, cash_flow_type, amount, remarks) VALUES
(1, NULL, '2026-02-24 11:46:28', 'OTHER_EXPENSE', -2000.00, '证券转银行-中国银行');

-- 2026-03-04 银行转证券
INSERT INTO cash_flows (portfolio_id, etf_id, cash_flow_time, cash_flow_type, amount, remarks) VALUES
(1, NULL, '2026-03-04 09:35:37', 'OTHER_INCOME', 6500.00, '银行转证券-中国银行');

-- 2026-04-02 银行转证券
INSERT INTO cash_flows (portfolio_id, etf_id, cash_flow_time, cash_flow_type, amount, remarks) VALUES
(1, NULL, '2026-04-02 14:30:26', 'OTHER_INCOME', 2000.00, '银行转证券-中国银行');

-- 2026-04-03 银行转证券
INSERT INTO cash_flows (portfolio_id, etf_id, cash_flow_time, cash_flow_type, amount, remarks) VALUES
(1, NULL, '2026-04-03 13:32:43', 'OTHER_INCOME', 3000.00, '银行转证券-中国银行');

-- 2026-05-06 银行转证券
INSERT INTO cash_flows (portfolio_id, etf_id, cash_flow_time, cash_flow_type, amount, remarks) VALUES
(1, NULL, '2026-05-06 09:02:57', 'OTHER_INCOME', 2500.00, '银行转证券-中国银行');
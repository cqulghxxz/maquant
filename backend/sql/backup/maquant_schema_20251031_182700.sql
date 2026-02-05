-- MySQL dump 10.13  Distrib 5.7.44, for Linux (x86_64)
--
-- Host: 127.0.0.1    Database: maquant
-- ------------------------------------------------------
-- Server version	5.7.44

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `cash_accounts`
--

DROP TABLE IF EXISTS `cash_accounts`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `cash_accounts` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `portfolio_id` int(11) NOT NULL,
  `account_name` varchar(50) COLLATE utf8mb4_unicode_ci DEFAULT '',
  `currency` varchar(3) COLLATE utf8mb4_unicode_ci DEFAULT 'CNY',
  `available_balance` decimal(15,2) DEFAULT '0.00',
  `frozen_balance` decimal(15,2) DEFAULT '0.00',
  `total_balance` decimal(15,2) DEFAULT '0.00',
  `status` enum('ACTIVE','INACTIVE') COLLATE utf8mb4_unicode_ci DEFAULT 'ACTIVE',
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `portfolio_id` (`portfolio_id`),
  CONSTRAINT `cash_accounts_ibfk_1` FOREIGN KEY (`portfolio_id`) REFERENCES `strategic_portfolios` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `cash_transactions`
--

DROP TABLE IF EXISTS `cash_transactions`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `cash_transactions` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `account_id` int(11) NOT NULL,
  `transaction_type` enum('INITIAL','DEPOSIT','WITHDRAW','DIVIDEND','INTEREST','FEE','REBALANCE_IN','REBALANCE_OUT') COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `amount` decimal(15,2) NOT NULL,
  `balance_before` decimal(15,2) NOT NULL,
  `balance_after` decimal(15,2) NOT NULL,
  `transaction_date` datetime NOT NULL,
  `description` text COLLATE utf8mb4_unicode_ci,
  `related_order_id` varchar(64) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `account_id` (`account_id`),
  CONSTRAINT `cash_transactions_ibfk_1` FOREIGN KEY (`account_id`) REFERENCES `cash_accounts` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `dividend_records`
--

DROP TABLE IF EXISTS `dividend_records`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `dividend_records` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `portfolio_id` int(11) NOT NULL,
  `etf_id` int(11) NOT NULL,
  `dividend_per_share` decimal(8,4) NOT NULL COMMENT '每股股息金额',
  `total_dividend` decimal(12,2) NOT NULL COMMENT '总股息金额',
  `ex_dividend_date` date NOT NULL COMMENT '除权除息日',
  `payment_date` date NOT NULL COMMENT '派息日',
  `reinvested` tinyint(1) DEFAULT '0' COMMENT '是否已再投资',
  `reinvested_date` date DEFAULT NULL COMMENT '再投资日期',
  `related_transaction_id` bigint(20) DEFAULT NULL COMMENT '关联的交易记录ID',
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `etf_id` (`etf_id`),
  KEY `idx_portfolio_date` (`portfolio_id`,`ex_dividend_date`),
  KEY `idx_reinvestment_status` (`reinvested`,`payment_date`),
  CONSTRAINT `dividend_records_ibfk_1` FOREIGN KEY (`portfolio_id`) REFERENCES `strategic_portfolios` (`id`),
  CONSTRAINT `dividend_records_ibfk_2` FOREIGN KEY (`etf_id`) REFERENCES `strategic_etfs` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `etf_daily_prices`
--

DROP TABLE IF EXISTS `etf_daily_prices`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `etf_daily_prices` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `etf_code` varchar(20) COLLATE utf8mb4_unicode_ci NOT NULL,
  `price_date` date NOT NULL,
  `close_price` decimal(10,4) NOT NULL,
  `volume` bigint(20) DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `adjustment_factor` decimal(10,6) DEFAULT '1.000000',
  `turnover_rate` decimal(8,4) DEFAULT NULL,
  `version` int(11) DEFAULT '1',
  `pe_ttm_percentile` decimal(5,2) DEFAULT NULL COMMENT 'PE-TTM历史分位数(泡沫阀必需)',
  `volume_ratio_20d` decimal(8,4) DEFAULT NULL COMMENT '20日成交量/月均量(流动性阀必需)',
  `moving_avg_200d` decimal(10,4) DEFAULT NULL COMMENT '200日移动平均线(返场条件必需)',
  `historical_high` decimal(10,4) DEFAULT NULL COMMENT '历史最高价(智能定投触发)',
  `avg_volume_20d` bigint(20) DEFAULT NULL COMMENT '20日平均成交量(流动性阀计算)',
  PRIMARY KEY (`id`),
  UNIQUE KEY `unique_etf_date` (`etf_code`,`price_date`),
  KEY `idx_etf_code` (`etf_code`),
  KEY `idx_price_date` (`price_date`)
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `investment_plans`
--

DROP TABLE IF EXISTS `investment_plans`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `investment_plans` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `portfolio_id` int(11) NOT NULL,
  `plan_type` enum('regular','smart') COLLATE utf8mb4_unicode_ci DEFAULT 'regular',
  `scheduled_date` date NOT NULL,
  `scheduled_amount` decimal(12,2) NOT NULL,
  `actual_amount` decimal(12,2) DEFAULT NULL,
  `status` enum('scheduled','executed','skipped') COLLATE utf8mb4_unicode_ci DEFAULT 'scheduled',
  `execution_notes` text COLLATE utf8mb4_unicode_ci,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `executed_at` timestamp NULL DEFAULT NULL,
  `version` int(11) DEFAULT '1',
  `remarks` text COLLATE utf8mb4_unicode_ci,
  PRIMARY KEY (`id`),
  KEY `portfolio_id` (`portfolio_id`),
  KEY `idx_scheduled_date` (`scheduled_date`),
  CONSTRAINT `investment_plans_ibfk_1` FOREIGN KEY (`portfolio_id`) REFERENCES `strategic_portfolios` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `message_records`
--

DROP TABLE IF EXISTS `message_records`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `message_records` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `message_id` varchar(64) COLLATE utf8mb4_unicode_ci NOT NULL,
  `template_code` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  `portfolio_id` int(11) NOT NULL,
  `trigger_type` enum('THRESHOLD','ANNUAL','RISK','SYSTEM') COLLATE utf8mb4_unicode_ci NOT NULL,
  `trigger_data` json NOT NULL,
  `title` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL,
  `content` json NOT NULL,
  `priority` enum('LOW','MEDIUM','HIGH','URGENT') COLLATE utf8mb4_unicode_ci NOT NULL,
  `status` enum('PENDING','SENT','FAILED','READ','CONFIRMED') COLLATE utf8mb4_unicode_ci DEFAULT 'PENDING',
  `scheduled_time` datetime NOT NULL,
  `sent_time` datetime DEFAULT NULL,
  `read_time` datetime DEFAULT NULL,
  `expires_at` datetime DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `read_count` int(11) DEFAULT '0',
  `response_time` int(11) DEFAULT NULL,
  `version` int(11) DEFAULT '1',
  PRIMARY KEY (`id`),
  UNIQUE KEY `message_id` (`message_id`),
  KEY `idx_message_id` (`message_id`),
  KEY `idx_status_time` (`status`,`scheduled_time`),
  KEY `fk_message_records_template` (`template_code`),
  CONSTRAINT `fk_message_records_template` FOREIGN KEY (`template_code`) REFERENCES `message_templates` (`template_code`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `message_templates`
--

DROP TABLE IF EXISTS `message_templates`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `message_templates` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `template_code` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  `template_name` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `message_type` enum('REBALANCE','RISK','SYSTEM') COLLATE utf8mb4_unicode_ci NOT NULL,
  `priority` enum('LOW','MEDIUM','HIGH','URGENT') COLLATE utf8mb4_unicode_ci DEFAULT 'MEDIUM',
  `title_template` text COLLATE utf8mb4_unicode_ci NOT NULL,
  `content_template` json NOT NULL,
  `channels` json NOT NULL,
  `is_active` tinyint(1) DEFAULT '1',
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `template_code` (`template_code`),
  KEY `idx_template_code` (`template_code`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Temporary table structure for view `portfolio_equity_metrics`
--

DROP TABLE IF EXISTS `portfolio_equity_metrics`;
/*!50001 DROP VIEW IF EXISTS `portfolio_equity_metrics`*/;
SET @saved_cs_client     = @@character_set_client;
SET character_set_client = utf8;
/*!50001 CREATE VIEW `portfolio_equity_metrics` AS SELECT 
 1 AS `portfolio_id`,
 1 AS `portfolio_name`,
 1 AS `equity_value`,
 1 AS `equity_peak_value`,
 1 AS `equity_drawdown_percent`,
 1 AS `total_portfolio_value`,
 1 AS `cash_and_bonds_value`,
 1 AS `equity_peak_date`*/;
SET character_set_client = @saved_cs_client;

--
-- Table structure for table `portfolio_holdings`
--

DROP TABLE IF EXISTS `portfolio_holdings`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `portfolio_holdings` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `portfolio_id` int(11) NOT NULL,
  `etf_id` int(11) NOT NULL,
  `quantity` int(11) NOT NULL,
  `avg_cost` decimal(10,4) NOT NULL,
  `market_value` decimal(12,2) DEFAULT NULL,
  `current_weight` decimal(5,4) DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  `unrealized_pnl` decimal(12,4) DEFAULT NULL,
  `cost_value` decimal(12,2) DEFAULT NULL,
  `unrealized_pnl_percent` decimal(8,4) DEFAULT NULL COMMENT '未实现盈亏百分比',
  `last_rebalanced` date DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `unique_portfolio_etf` (`portfolio_id`,`etf_id`),
  KEY `etf_id` (`etf_id`),
  KEY `idx_portfolio_etf` (`portfolio_id`,`etf_id`),
  KEY `idx_market_value` (`market_value`),
  CONSTRAINT `portfolio_holdings_ibfk_1` FOREIGN KEY (`portfolio_id`) REFERENCES `strategic_portfolios` (`id`) ON DELETE CASCADE,
  CONSTRAINT `portfolio_holdings_ibfk_2` FOREIGN KEY (`etf_id`) REFERENCES `strategic_etfs` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=19 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `portfolio_transactions`
--

DROP TABLE IF EXISTS `portfolio_transactions`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `portfolio_transactions` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `portfolio_id` int(11) NOT NULL,
  `etf_id` int(11) NOT NULL,
  `transaction_type` enum('buy','sell') COLLATE utf8mb4_unicode_ci NOT NULL,
  `quantity` int(11) NOT NULL,
  `price` decimal(10,4) NOT NULL,
  `amount` decimal(12,2) NOT NULL,
  `transaction_date` datetime NOT NULL,
  `signal_id` int(11) DEFAULT NULL,
  `notes` text COLLATE utf8mb4_unicode_ci,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `order_id` varchar(64) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `execution_status` enum('PLANNED','EXECUTING','FILLED','CANCELLED','REJECTED') COLLATE utf8mb4_unicode_ci DEFAULT 'PLANNED',
  `fill_quantity` int(11) DEFAULT NULL,
  `fill_price` decimal(10,4) DEFAULT NULL,
  `commission` decimal(10,2) DEFAULT '0.00',
  `filled_at` datetime DEFAULT NULL,
  `trade_id` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `settlement_status` enum('PENDING','SETTLED','FAILED') COLLATE utf8mb4_unicode_ci DEFAULT 'PENDING',
  `settlement_date` date DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `portfolio_id` (`portfolio_id`),
  KEY `etf_id` (`etf_id`),
  KEY `signal_id` (`signal_id`),
  KEY `idx_transaction_date` (`transaction_date`),
  KEY `idx_order_id` (`order_id`),
  CONSTRAINT `fk_transactions_order` FOREIGN KEY (`order_id`) REFERENCES `trade_orders` (`order_id`),
  CONSTRAINT `portfolio_transactions_ibfk_1` FOREIGN KEY (`portfolio_id`) REFERENCES `strategic_portfolios` (`id`),
  CONSTRAINT `portfolio_transactions_ibfk_2` FOREIGN KEY (`etf_id`) REFERENCES `strategic_etfs` (`id`),
  CONSTRAINT `portfolio_transactions_ibfk_3` FOREIGN KEY (`signal_id`) REFERENCES `rebalance_signals` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `rebalance_signals`
--

DROP TABLE IF EXISTS `rebalance_signals`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `rebalance_signals` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `portfolio_id` int(11) NOT NULL,
  `etf_id` int(11) NOT NULL,
  `signal_type` enum('threshold','annual','risk_control') COLLATE utf8mb4_unicode_ci NOT NULL,
  `trigger_reason` text COLLATE utf8mb4_unicode_ci NOT NULL,
  `current_weight` decimal(5,4) NOT NULL,
  `target_weight` decimal(5,4) NOT NULL,
  `action_type` enum('buy','sell') COLLATE utf8mb4_unicode_ci NOT NULL,
  `adjustment_amount` decimal(12,2) NOT NULL,
  `status` enum('pending','executed','cancelled') COLLATE utf8mb4_unicode_ci DEFAULT 'pending',
  `generated_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `executed_at` timestamp NULL DEFAULT NULL,
  `message_id` varchar(64) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `notification_status` enum('PENDING','SENT','CONFIRMED') COLLATE utf8mb4_unicode_ci DEFAULT 'PENDING',
  `sent_time` datetime DEFAULT NULL,
  `deviation_percent` decimal(8,4) DEFAULT NULL,
  `priority` enum('LOW','MEDIUM','HIGH') COLLATE utf8mb4_unicode_ci DEFAULT 'MEDIUM',
  `expire_time` datetime DEFAULT NULL,
  `remarks` text COLLATE utf8mb4_unicode_ci,
  `version` int(11) DEFAULT '1',
  PRIMARY KEY (`id`),
  KEY `etf_id` (`etf_id`),
  KEY `idx_portfolio_status` (`portfolio_id`,`status`),
  KEY `idx_generated_at` (`generated_at`),
  KEY `idx_message_id` (`message_id`),
  KEY `idx_rebalance_signals_priority` (`priority`,`generated_at`),
  CONSTRAINT `fk_rebalance_signals_message` FOREIGN KEY (`message_id`) REFERENCES `message_records` (`message_id`),
  CONSTRAINT `rebalance_signals_ibfk_1` FOREIGN KEY (`portfolio_id`) REFERENCES `strategic_portfolios` (`id`),
  CONSTRAINT `rebalance_signals_ibfk_2` FOREIGN KEY (`etf_id`) REFERENCES `strategic_etfs` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `risk_executions`
--

DROP TABLE IF EXISTS `risk_executions`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `risk_executions` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `risk_event_id` int(11) NOT NULL,
  `order_id` varchar(64) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `action_type` enum('REBALANCE','REDUCE_POSITION','STOP_LOSS','CASH_IN') COLLATE utf8mb4_unicode_ci NOT NULL,
  `executed_actions` json NOT NULL,
  `executed_by` int(11) DEFAULT NULL,
  `executed_at` datetime DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `execution_status` enum('PENDING','EXECUTING','COMPLETED','FAILED') COLLATE utf8mb4_unicode_ci DEFAULT 'PENDING',
  `error_message` text COLLATE utf8mb4_unicode_ci,
  `version` int(11) DEFAULT '1',
  PRIMARY KEY (`id`),
  KEY `idx_risk_event` (`risk_event_id`),
  KEY `idx_order_id` (`order_id`),
  CONSTRAINT `risk_executions_ibfk_1` FOREIGN KEY (`risk_event_id`) REFERENCES `risk_monitors` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `risk_monitors`
--

DROP TABLE IF EXISTS `risk_monitors`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `risk_monitors` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `portfolio_id` int(11) NOT NULL,
  `monitor_type` enum('drawdown','bubble','liquidity','fundamental') COLLATE utf8mb4_unicode_ci NOT NULL,
  `current_value` decimal(15,4) DEFAULT NULL,
  `threshold_value` decimal(15,4) DEFAULT NULL,
  `alert_level` enum('yellow','orange','red') COLLATE utf8mb4_unicode_ci NOT NULL,
  `suggested_action` text COLLATE utf8mb4_unicode_ci NOT NULL,
  `status` enum('active','triggered','resolved') COLLATE utf8mb4_unicode_ci DEFAULT 'active',
  `triggered_at` timestamp NULL DEFAULT NULL,
  `resolved_at` timestamp NULL DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `rule_code` varchar(50) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `triggered_conditions` json DEFAULT NULL,
  `recommended_actions` json DEFAULT NULL,
  `message_id` varchar(64) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `alert_sent` tinyint(1) DEFAULT '0',
  `alert_sent_time` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `idx_monitor_status` (`portfolio_id`,`status`),
  KEY `idx_rule_code` (`rule_code`),
  KEY `idx_alert_status` (`alert_sent`,`alert_level`),
  KEY `fk_risk_monitors_message` (`message_id`),
  CONSTRAINT `fk_risk_monitors_message` FOREIGN KEY (`message_id`) REFERENCES `message_records` (`message_id`),
  CONSTRAINT `fk_risk_monitors_rule` FOREIGN KEY (`rule_code`) REFERENCES `risk_rules` (`rule_code`),
  CONSTRAINT `risk_monitors_ibfk_1` FOREIGN KEY (`portfolio_id`) REFERENCES `strategic_portfolios` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `risk_rules`
--

DROP TABLE IF EXISTS `risk_rules`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `risk_rules` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `rule_code` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  `rule_name` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `rule_type` enum('DRAWDOWN','BUBBLE','FUNDAMENTAL','LIQUIDITY') COLLATE utf8mb4_unicode_ci NOT NULL,
  `risk_level` enum('GREEN','YELLOW','ORANGE','RED') COLLATE utf8mb4_unicode_ci NOT NULL,
  `conditions` json NOT NULL,
  `actions` json NOT NULL,
  `is_active` tinyint(1) DEFAULT '1',
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  `description` text COLLATE utf8mb4_unicode_ci,
  `condition_type` enum('THRESHOLD','PERCENTAGE','ABSOLUTE') COLLATE utf8mb4_unicode_ci DEFAULT 'THRESHOLD',
  `monitor_frequency` enum('REALTIME','5MIN','30MIN','HOURLY','DAILY') COLLATE utf8mb4_unicode_ci DEFAULT '5MIN',
  `version` int(11) DEFAULT '1',
  PRIMARY KEY (`id`),
  UNIQUE KEY `rule_code` (`rule_code`),
  KEY `idx_rule_code` (`rule_code`),
  KEY `idx_risk_level` (`risk_level`),
  KEY `idx_risk_rules_frequency` (`monitor_frequency`,`is_active`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `safety_valve_reentry`
--

DROP TABLE IF EXISTS `safety_valve_reentry`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `safety_valve_reentry` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `portfolio_id` int(11) NOT NULL,
  `valve_type` enum('bubble','liquidity','fundamental') COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '安全阀类型',
  `triggered_etf_id` int(11) DEFAULT NULL COMMENT '触发的ETF ID',
  `triggered_at` datetime NOT NULL COMMENT '触发时间',
  `original_weight` decimal(5,4) DEFAULT NULL COMMENT '原始目标权重',
  `current_weight` decimal(5,4) DEFAULT NULL COMMENT '当前权重',
  `reentry_conditions` json NOT NULL COMMENT '返场条件',
  `current_status` enum('triggered','monitoring','reentered') COLLATE utf8mb4_unicode_ci DEFAULT 'triggered' COMMENT '当前状态',
  `conditions_met` json DEFAULT NULL COMMENT '已满足的条件',
  `reentered_at` datetime DEFAULT NULL COMMENT '返场完成时间',
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `portfolio_id` (`portfolio_id`),
  KEY `triggered_etf_id` (`triggered_etf_id`),
  KEY `idx_valve_status` (`valve_type`,`current_status`),
  KEY `idx_triggered_date` (`triggered_at`),
  KEY `idx_reentry_monitoring` (`current_status`,`triggered_at`),
  CONSTRAINT `safety_valve_reentry_ibfk_1` FOREIGN KEY (`portfolio_id`) REFERENCES `strategic_portfolios` (`id`),
  CONSTRAINT `safety_valve_reentry_ibfk_2` FOREIGN KEY (`triggered_etf_id`) REFERENCES `strategic_etfs` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `strategic_etfs`
--

DROP TABLE IF EXISTS `strategic_etfs`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `strategic_etfs` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `etf_code` varchar(20) COLLATE utf8mb4_unicode_ci NOT NULL,
  `etf_name` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `asset_class` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  `target_weight` decimal(5,4) NOT NULL,
  `tolerance_lower` decimal(5,4) NOT NULL,
  `tolerance_upper` decimal(5,4) NOT NULL,
  `description` text COLLATE utf8mb4_unicode_ci,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `current_price` decimal(10,4) DEFAULT NULL,
  `price_change` decimal(10,4) DEFAULT NULL,
  `change_percent` decimal(8,4) DEFAULT NULL,
  `last_price_update` timestamp NULL DEFAULT NULL,
  `is_active` tinyint(1) DEFAULT '1',
  `currency` varchar(3) COLLATE utf8mb4_unicode_ci DEFAULT 'CNY',
  `risk_level` enum('LOW','MEDIUM','HIGH') COLLATE utf8mb4_unicode_ci DEFAULT 'MEDIUM',
  `liquidity_level` enum('HIGH','MEDIUM','LOW') COLLATE utf8mb4_unicode_ci DEFAULT 'HIGH',
  `created_by` varchar(50) COLLATE utf8mb4_unicode_ci DEFAULT 'system',
  PRIMARY KEY (`id`),
  UNIQUE KEY `etf_code` (`etf_code`),
  KEY `idx_etf_code` (`etf_code`),
  KEY `idx_asset_class` (`asset_class`),
  KEY `idx_risk_level` (`risk_level`)
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `strategic_portfolios`
--

DROP TABLE IF EXISTS `strategic_portfolios`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `strategic_portfolios` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `portfolio_name` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT '',
  `description` text COLLATE utf8mb4_unicode_ci,
  `initial_capital` decimal(15,2) NOT NULL DEFAULT '300000.00',
  `annual_investment` decimal(15,2) NOT NULL DEFAULT '50000.00',
  `investment_period` int(11) NOT NULL DEFAULT '8' COMMENT '()',
  `current_value` decimal(15,2) DEFAULT '0.00',
  `peak_value` decimal(15,2) DEFAULT '0.00',
  `last_annual_rebalance` date DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  `risk_tolerance` enum('LOW','MEDIUM','HIGH') COLLATE utf8mb4_unicode_ci DEFAULT 'MEDIUM',
  `started_date` date DEFAULT NULL,
  `expected_end_date` date DEFAULT NULL,
  `rebalance_method` enum('THRESHOLD','ANNUAL','HYBRID') COLLATE utf8mb4_unicode_ci DEFAULT 'HYBRID',
  `status` enum('ACTIVE','PAUSED','CLOSED') COLLATE utf8mb4_unicode_ci DEFAULT 'ACTIVE',
  `equity_peak_value` decimal(15,2) DEFAULT '0.00',
  `equity_peak_date` date DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `trade_orders`
--

DROP TABLE IF EXISTS `trade_orders`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `trade_orders` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `order_id` varchar(64) COLLATE utf8mb4_unicode_ci NOT NULL,
  `message_id` varchar(64) COLLATE utf8mb4_unicode_ci NOT NULL,
  `portfolio_id` int(11) NOT NULL,
  `order_type` enum('REBALANCE','RISK','MANUAL') COLLATE utf8mb4_unicode_ci NOT NULL,
  `status` enum('PENDING','CONFIRMED','EXECUTING','COMPLETED','CANCELLED','FAILED') COLLATE utf8mb4_unicode_ci DEFAULT 'PENDING',
  `instructions` json NOT NULL,
  `total_amount` decimal(12,2) NOT NULL,
  `filled_amount` decimal(12,2) DEFAULT '0.00',
  `confirmed_by` int(11) DEFAULT NULL,
  `confirmed_at` datetime DEFAULT NULL,
  `executed_at` datetime DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `total_quantity` int(11) DEFAULT NULL,
  `avg_price` decimal(10,4) DEFAULT NULL,
  `validity_period` datetime DEFAULT NULL,
  `version` int(11) DEFAULT '1',
  PRIMARY KEY (`id`),
  UNIQUE KEY `order_id` (`order_id`),
  KEY `idx_message_id` (`message_id`),
  KEY `idx_status` (`status`),
  KEY `idx_trade_orders_validity` (`validity_period`,`status`),
  CONSTRAINT `fk_trade_orders_message` FOREIGN KEY (`message_id`) REFERENCES `message_records` (`message_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `users`
--

DROP TABLE IF EXISTS `users`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `users` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `username` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  `password_hash` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL,
  `role` enum('admin','user','viewer') COLLATE utf8mb4_unicode_ci DEFAULT 'viewer',
  `is_active` tinyint(1) DEFAULT '1',
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `last_login` timestamp NULL DEFAULT NULL,
  `login_attempts` int(11) DEFAULT '0',
  `locked_until` timestamp NULL DEFAULT NULL,
  `version` int(11) DEFAULT '1',
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `weight_history`
--

DROP TABLE IF EXISTS `weight_history`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `weight_history` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `portfolio_id` int(11) NOT NULL,
  `snapshot_date` date NOT NULL COMMENT '快照日期',
  `snapshot_time` time DEFAULT '15:00:00' COMMENT '快照时间(收盘后)',
  `total_equity_value` decimal(15,2) NOT NULL COMMENT '权益类资产总值',
  `total_portfolio_value` decimal(15,2) NOT NULL COMMENT '组合总资产值',
  `weights_json` json NOT NULL COMMENT '各ETF权重快照',
  `equity_peak_value` decimal(15,2) NOT NULL COMMENT '权益类历史峰值',
  `equity_drawdown_percent` decimal(8,4) NOT NULL COMMENT '权益类回撤百分比',
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `unique_portfolio_date` (`portfolio_id`,`snapshot_date`),
  KEY `idx_snapshot_date` (`snapshot_date`),
  KEY `idx_drawdown` (`equity_drawdown_percent`),
  CONSTRAINT `weight_history_ibfk_1` FOREIGN KEY (`portfolio_id`) REFERENCES `strategic_portfolios` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Final view structure for view `portfolio_equity_metrics`
--

/*!50001 DROP VIEW IF EXISTS `portfolio_equity_metrics`*/;
/*!50001 SET @saved_cs_client          = @@character_set_client */;
/*!50001 SET @saved_cs_results         = @@character_set_results */;
/*!50001 SET @saved_col_connection     = @@collation_connection */;
/*!50001 SET character_set_client      = utf8 */;
/*!50001 SET character_set_results     = utf8 */;
/*!50001 SET collation_connection      = utf8_general_ci */;
/*!50001 CREATE ALGORITHM=UNDEFINED */
/*!50013 DEFINER=`root`@`%` SQL SECURITY DEFINER */
/*!50001 VIEW `portfolio_equity_metrics` AS select `p`.`id` AS `portfolio_id`,`p`.`portfolio_name` AS `portfolio_name`,sum((case when (`se`.`asset_class` <> '固收债券') then (`ph`.`quantity` * `se`.`current_price`) else 0 end)) AS `equity_value`,`p`.`equity_peak_value` AS `equity_peak_value`,(case when (`p`.`equity_peak_value` > 0) then round((((`p`.`equity_peak_value` - sum((case when (`se`.`asset_class` <> '固收债券') then (`ph`.`quantity` * `se`.`current_price`) else 0 end))) / `p`.`equity_peak_value`) * 100),2) else 0 end) AS `equity_drawdown_percent`,(sum((`ph`.`quantity` * `se`.`current_price`)) + coalesce(`ca`.`total_balance`,0)) AS `total_portfolio_value`,coalesce(`ca`.`total_balance`,0) AS `cash_and_bonds_value`,`p`.`equity_peak_date` AS `equity_peak_date` from (((`strategic_portfolios` `p` left join `portfolio_holdings` `ph` on((`p`.`id` = `ph`.`portfolio_id`))) left join `strategic_etfs` `se` on((`ph`.`etf_id` = `se`.`id`))) left join `cash_accounts` `ca` on(((`p`.`id` = `ca`.`portfolio_id`) and (`ca`.`status` = 'ACTIVE')))) where (`p`.`status` = 'ACTIVE') group by `p`.`id`,`p`.`portfolio_name`,`p`.`equity_peak_value`,`p`.`equity_peak_date`,`ca`.`total_balance` */;
/*!50001 SET character_set_client      = @saved_cs_client */;
/*!50001 SET character_set_results     = @saved_cs_results */;
/*!50001 SET collation_connection      = @saved_col_connection */;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2025-10-31 18:27:00

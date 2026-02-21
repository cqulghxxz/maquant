-- MySQL dump 10.13  Distrib 5.7.44, for Linux (x86_64)
--
-- Host: localhost    Database: maquant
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
-- Dumping data for table `cash_accounts`
--

LOCK TABLES `cash_accounts` WRITE;
/*!40000 ALTER TABLE `cash_accounts` DISABLE KEYS */;
INSERT INTO `cash_accounts` VALUES (1,1,'','CNY',4669.34,0.00,4669.34,'ACTIVE','2025-10-13 03:20:24','2026-01-09 12:29:42');
/*!40000 ALTER TABLE `cash_accounts` ENABLE KEYS */;
UNLOCK TABLES;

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
-- Dumping data for table `cash_transactions`
--

LOCK TABLES `cash_transactions` WRITE;
/*!40000 ALTER TABLE `cash_transactions` DISABLE KEYS */;
INSERT INTO `cash_transactions` VALUES (1,1,'INITIAL',300000.00,0.00,300000.00,'2025-10-13 11:20:38','30',NULL,'2025-10-13 03:20:38');
/*!40000 ALTER TABLE `cash_transactions` ENABLE KEYS */;
UNLOCK TABLES;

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
-- Dumping data for table `dividend_records`
--

LOCK TABLES `dividend_records` WRITE;
/*!40000 ALTER TABLE `dividend_records` DISABLE KEYS */;
/*!40000 ALTER TABLE `dividend_records` ENABLE KEYS */;
UNLOCK TABLES;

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
-- Dumping data for table `etf_daily_prices`
--

LOCK TABLES `etf_daily_prices` WRITE;
/*!40000 ALTER TABLE `etf_daily_prices` DISABLE KEYS */;
INSERT INTO `etf_daily_prices` VALUES (1,'159915.XSHE','2025-10-12',3.0950,NULL,'2025-10-12 12:47:36',1.000000,NULL,1,NULL,NULL,NULL,NULL,NULL),(2,'159920.XSHE','2025-10-12',1.6220,NULL,'2025-10-12 12:47:36',1.000000,NULL,1,NULL,NULL,NULL,NULL,NULL),(3,'510330.XSHG','2025-10-12',4.7850,NULL,'2025-10-12 12:47:36',1.000000,NULL,1,NULL,NULL,NULL,NULL,NULL),(4,'510500.XSHG','2025-10-12',7.5050,NULL,'2025-10-12 12:47:36',1.000000,NULL,1,NULL,NULL,NULL,NULL,NULL),(5,'511260.XSHG','2025-10-12',134.3150,NULL,'2025-10-12 12:47:36',1.000000,NULL,1,NULL,NULL,NULL,NULL,NULL),(6,'513100.XSHG','2025-10-12',1.8600,NULL,'2025-10-12 12:47:36',1.000000,NULL,1,NULL,NULL,NULL,NULL,NULL);
/*!40000 ALTER TABLE `etf_daily_prices` ENABLE KEYS */;
UNLOCK TABLES;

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
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `investment_plans`
--

LOCK TABLES `investment_plans` WRITE;
/*!40000 ALTER TABLE `investment_plans` DISABLE KEYS */;
INSERT INTO `investment_plans` VALUES (1,1,'regular','2026-01-06',12500.00,NULL,'scheduled',NULL,'2025-10-06 02:31:29',NULL,1,NULL),(2,1,'regular','2025-03-31',7500.00,NULL,'scheduled',NULL,'2025-11-05 13:04:09',NULL,1,NULL),(3,1,'regular','2025-06-30',7500.00,NULL,'scheduled',NULL,'2025-11-05 13:04:09',NULL,1,NULL),(4,1,'regular','2025-09-30',7500.00,NULL,'scheduled',NULL,'2025-11-05 13:04:09',NULL,1,NULL),(5,1,'regular','2025-12-30',7500.00,NULL,'scheduled',NULL,'2025-11-05 13:04:09',NULL,1,NULL);
/*!40000 ALTER TABLE `investment_plans` ENABLE KEYS */;
UNLOCK TABLES;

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
-- Dumping data for table `message_records`
--

LOCK TABLES `message_records` WRITE;
/*!40000 ALTER TABLE `message_records` DISABLE KEYS */;
/*!40000 ALTER TABLE `message_records` ENABLE KEYS */;
UNLOCK TABLES;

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
-- Dumping data for table `message_templates`
--

LOCK TABLES `message_templates` WRITE;
/*!40000 ALTER TABLE `message_templates` DISABLE KEYS */;
/*!40000 ALTER TABLE `message_templates` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `operation_orders`
--

DROP TABLE IF EXISTS `operation_orders`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `operation_orders` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `operation_signal_id` int(11) NOT NULL,
  `etf_code` varchar(20) NOT NULL COMMENT 'ETFä»£ç ',
  `action` enum('BUY','SELL') NOT NULL COMMENT 'æ“ä½œæ–¹å‘',
  `amount` decimal(15,2) NOT NULL COMMENT 'æ“ä½œé‡‘é¢ï¼ˆäººæ°‘å¸ï¼‰',
  `reference_price` decimal(10,4) NOT NULL COMMENT 'è®¡ç®—å‚è€ƒä»·',
  `limit_price` decimal(10,4) NOT NULL COMMENT 'é™ä»·',
  `actual_price` decimal(10,4) DEFAULT NULL COMMENT 'å®žé™…æˆäº¤ä»·',
  `actual_shares` int(11) DEFAULT NULL COMMENT 'å®žé™…æˆäº¤è‚¡æ•°',
  `order_status` enum('PENDING','PARTIAL_FILLED','FILLED','CANCELLED') NOT NULL DEFAULT 'PENDING',
  `created_at` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `idx_etf_code` (`etf_code`),
  KEY `idx_order_status` (`order_status`),
  KEY `idx_operation_signal_id` (`operation_signal_id`),
  CONSTRAINT `operation_orders_ibfk_1` FOREIGN KEY (`operation_signal_id`) REFERENCES `operation_signals` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COMMENT='æ“ä½œè®¢å•è¡¨';
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `operation_orders`
--

LOCK TABLES `operation_orders` WRITE;
/*!40000 ALTER TABLE `operation_orders` DISABLE KEYS */;
INSERT INTO `operation_orders` VALUES (1,1,'510330.XSHG','SELL',13500.00,4.8320,4.8078,NULL,NULL,'PENDING','2025-11-03 14:01:58','2025-11-03 14:01:58'),(2,1,'159915.XSHE','SELL',9000.00,3.1760,3.1601,NULL,NULL,'PENDING','2025-11-03 14:01:58','2025-11-03 14:01:58'),(3,2,'510330.XSHG','SELL',13500.00,4.8320,4.8078,NULL,NULL,'PENDING','2025-11-03 14:17:26','2025-11-03 14:17:26'),(4,2,'159915.XSHE','SELL',9000.00,3.1760,3.1601,NULL,NULL,'PENDING','2025-11-03 14:17:26','2025-11-03 14:17:26'),(5,3,'510330.XSHG','SELL',13500.00,4.8320,4.8078,NULL,NULL,'PENDING','2025-11-03 14:19:30','2025-11-03 14:19:30'),(6,3,'159915.XSHE','SELL',9000.00,3.1760,3.1601,NULL,NULL,'PENDING','2025-11-03 14:19:30','2025-11-03 14:19:30');
/*!40000 ALTER TABLE `operation_orders` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `operation_signals`
--

DROP TABLE IF EXISTS `operation_signals`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `operation_signals` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `trigger_source` enum('REBALANCE_THRESHOLD','REBALANCE_SCHEDULED','SAFETY_VALVE','L1_WITHDRAWAL') NOT NULL,
  `signal_level` enum('L1','L2','L3','L4','L5') NOT NULL,
  `trigger_data` json DEFAULT NULL COMMENT 'è§¦å‘æ—¶çš„å¿«ç…§æ•°æ®',
  `generated_at` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `status` enum('GENERATED','PENDING','EXECUTING','COMPLETED','INTERRUPTED') NOT NULL DEFAULT 'GENERATED',
  `portfolio_id` int(11) NOT NULL DEFAULT '1',
  PRIMARY KEY (`id`),
  KEY `idx_signal_level` (`signal_level`),
  KEY `idx_status` (`status`),
  KEY `idx_generated_at` (`generated_at`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COMMENT='æ“ä½œä¿¡å·è¡¨';
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `operation_signals`
--

LOCK TABLES `operation_signals` WRITE;
/*!40000 ALTER TABLE `operation_signals` DISABLE KEYS */;
INSERT INTO `operation_signals` VALUES (1,'REBALANCE_THRESHOLD','L3','{\"check_time\": \"2025-11-03T14:01:58.873284\", \"breach_count\": 1, \"total_assets\": 255000}','2025-11-03 14:01:58','GENERATED',1),(2,'REBALANCE_THRESHOLD','L3','{\"check_time\": \"2025-11-03T14:17:26.752939\", \"breach_count\": 1, \"total_assets\": 255000}','2025-11-03 14:17:26','GENERATED',1),(3,'REBALANCE_THRESHOLD','L3','{\"check_time\": \"2025-11-03T14:19:30.398228\", \"breach_count\": 1, \"total_assets\": 255000}','2025-11-03 14:19:30','GENERATED',1);
/*!40000 ALTER TABLE `operation_signals` ENABLE KEYS */;
UNLOCK TABLES;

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
-- Dumping data for table `portfolio_holdings`
--

LOCK TABLES `portfolio_holdings` WRITE;
/*!40000 ALTER TABLE `portfolio_holdings` DISABLE KEYS */;
INSERT INTO `portfolio_holdings` VALUES (13,1,1,19200,4.7545,93484.80,0.2979,'2025-10-07 13:45:18','2026-02-05 10:39:53',2198.4000,88390.92,2.4082,NULL),(14,1,2,19200,3.2225,62169.60,0.1981,'2025-10-07 13:45:18','2026-02-05 10:39:53',297.6000,59803.10,0.4810,NULL),(15,1,3,6100,7.5323,50123.70,0.1597,'2025-10-07 13:45:18','2026-02-05 10:39:53',4176.6700,44434.67,9.0902,NULL),(16,1,4,24300,1.8438,44712.00,0.1425,'2025-10-07 13:45:18','2026-02-05 10:39:53',-92.3400,45369.78,-0.2061,NULL),(17,1,5,19700,1.6376,31657.90,0.1009,'2025-10-07 13:45:18','2026-02-05 10:39:53',-602.8200,29597.40,-1.8686,NULL),(18,1,6,200,133.4302,26983.20,0.0860,'2025-10-07 13:45:18','2026-02-05 10:39:53',297.1600,26852.64,1.1135,NULL);
/*!40000 ALTER TABLE `portfolio_holdings` ENABLE KEYS */;
UNLOCK TABLES;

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
-- Dumping data for table `portfolio_transactions`
--

LOCK TABLES `portfolio_transactions` WRITE;
/*!40000 ALTER TABLE `portfolio_transactions` DISABLE KEYS */;
/*!40000 ALTER TABLE `portfolio_transactions` ENABLE KEYS */;
UNLOCK TABLES;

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
-- Dumping data for table `rebalance_signals`
--

LOCK TABLES `rebalance_signals` WRITE;
/*!40000 ALTER TABLE `rebalance_signals` DISABLE KEYS */;
/*!40000 ALTER TABLE `rebalance_signals` ENABLE KEYS */;
UNLOCK TABLES;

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
-- Dumping data for table `risk_executions`
--

LOCK TABLES `risk_executions` WRITE;
/*!40000 ALTER TABLE `risk_executions` DISABLE KEYS */;
/*!40000 ALTER TABLE `risk_executions` ENABLE KEYS */;
UNLOCK TABLES;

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
-- Dumping data for table `risk_monitors`
--

LOCK TABLES `risk_monitors` WRITE;
/*!40000 ALTER TABLE `risk_monitors` DISABLE KEYS */;
INSERT INTO `risk_monitors` VALUES (1,1,'drawdown',0.0000,0.1500,'yellow','检查持仓，准备备用现金流，审视风控规则','active',NULL,NULL,'2025-10-06 02:31:29',NULL,NULL,NULL,NULL,0,NULL),(2,1,'drawdown',0.0000,0.2500,'orange','严格执行阈值再平衡，并将后续一期定投金额上浮50%','active',NULL,NULL,'2025-10-06 02:31:29',NULL,NULL,NULL,NULL,0,NULL),(3,1,'drawdown',0.0000,0.4000,'red','将整体权益仓位从90%降至70%','active',NULL,NULL,'2025-10-06 02:31:29',NULL,NULL,NULL,NULL,0,NULL);
/*!40000 ALTER TABLE `risk_monitors` ENABLE KEYS */;
UNLOCK TABLES;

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
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `risk_rules`
--

LOCK TABLES `risk_rules` WRITE;
/*!40000 ALTER TABLE `risk_rules` DISABLE KEYS */;
INSERT INTO `risk_rules` VALUES (1,'DRAWDOWN_YELLOW','黄色回撤预警','DRAWDOWN','YELLOW','{\"threshold\": 0.15}','{\"type\": \"ALERT\", \"message\": \"检查持仓，准备备用现金流\"}',1,'2025-11-05 13:03:52','2025-11-05 13:03:52',NULL,'THRESHOLD','5MIN',1),(2,'DRAWDOWN_ORANGE','橙色回撤预警','DRAWDOWN','ORANGE','{\"threshold\": 0.25}','{\"type\": \"REBALANCE\", \"message\": \"严格执行阈值再平衡，定投金额上浮50%\"}',1,'2025-11-05 13:03:52','2025-11-05 13:03:52',NULL,'THRESHOLD','5MIN',1),(3,'BUBBLE_VALVE','泡沫止盈阀','BUBBLE','RED','{\"gain_threshold\": 0.8, \"valuation_percentile\": 0.9}','{\"type\": \"REDUCE\", \"target_weight_ratio\": 0.75}',1,'2025-11-05 13:03:52','2025-11-05 13:03:52',NULL,'THRESHOLD','5MIN',1),(4,'LIQUIDITY_VALVE','流动性减仓阀','LIQUIDITY','RED','{\"volume_ratio\": 0.2, \"duration_days\": 5, \"drawdown_threshold\": 0.4}','{\"type\": \"REDUCE\", \"target_equity_ratio\": 0.7}',1,'2025-11-05 13:03:52','2025-11-05 13:03:52',NULL,'THRESHOLD','5MIN',1);
/*!40000 ALTER TABLE `risk_rules` ENABLE KEYS */;
UNLOCK TABLES;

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
-- Dumping data for table `safety_valve_reentry`
--

LOCK TABLES `safety_valve_reentry` WRITE;
/*!40000 ALTER TABLE `safety_valve_reentry` DISABLE KEYS */;
/*!40000 ALTER TABLE `safety_valve_reentry` ENABLE KEYS */;
UNLOCK TABLES;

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
-- Dumping data for table `strategic_etfs`
--

LOCK TABLES `strategic_etfs` WRITE;
/*!40000 ALTER TABLE `strategic_etfs` DISABLE KEYS */;
INSERT INTO `strategic_etfs` VALUES (1,'510330.XSHG','沪深300ETF','A股大盘',0.3000,0.2500,0.3500,'组合压舱石，大盘价值','2025-10-06 02:31:29',4.8690,-0.0280,-0.5720,'2026-02-05 10:38:40',1,'CNY','MEDIUM','HIGH','system'),(2,'159915.XSHE','创业板ETF','A股成长',0.2000,0.1400,0.2600,'核心进攻点，小盘创新','2025-10-06 02:31:29',3.2380,-0.0590,-1.7900,'2026-02-05 10:38:31',1,'CNY','MEDIUM','HIGH','system'),(3,'510500.XSHG','中证500ETF','A股中盘',0.1500,0.1000,0.2000,'成长性补充，中盘成长','2025-10-06 02:31:29',8.2170,-0.1710,-2.0390,'2026-02-05 10:38:44',1,'CNY','MEDIUM','HIGH','system'),(4,'513100.XSHG','纳指ETF','全球科技',0.1500,0.0900,0.2100,'全球科技龙头，分散风险','2025-10-06 02:31:29',1.8400,-0.0130,-0.7020,'2026-02-05 10:38:53',1,'CNY','MEDIUM','HIGH','system'),(5,'159920.XSHE','恒生ETF','离岸中国',0.1000,0.0500,0.1500,'离岸中国，估值洼地','2025-10-06 02:31:29',1.6070,-0.0070,-0.4340,'2026-02-05 10:38:36',1,'CNY','MEDIUM','HIGH','system'),(6,'511260.XSHG','国债ETF','固收债券',0.1000,0.0700,0.1300,'稳定器，流动性来源','2025-10-06 02:31:29',134.9160,0.1840,0.1370,'2026-02-05 10:38:49',1,'CNY','MEDIUM','HIGH','system');
/*!40000 ALTER TABLE `strategic_etfs` ENABLE KEYS */;
UNLOCK TABLES;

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
-- Dumping data for table `strategic_portfolios`
--

LOCK TABLES `strategic_portfolios` WRITE;
/*!40000 ALTER TABLE `strategic_portfolios` DISABLE KEYS */;
INSERT INTO `strategic_portfolios` VALUES (1,'进取型传子组合','为52岁的您构建的长期增长投资组合，计划持有8年以上，最终平稳交与下一代',307500.00,30000.00,8,313800.54,607992.98,NULL,'2025-10-06 02:31:29','2026-02-05 10:39:53','MEDIUM','2025-10-12','2033-10-12','THRESHOLD','ACTIVE',270000.00,'2025-10-31');
/*!40000 ALTER TABLE `strategic_portfolios` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `system_state`
--

DROP TABLE IF EXISTS `system_state`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `system_state` (
  `id` int(11) NOT NULL DEFAULT '1',
  `current_state` enum('NORMAL','PENDING','EXECUTING','EMERGENCY') NOT NULL DEFAULT 'NORMAL',
  `current_operation_id` int(11) DEFAULT NULL,
  `updated_at` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='ç³»ç»ŸçŠ¶æ€è¡¨ï¼ˆå•ä¾‹ï¼‰';
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `system_state`
--

LOCK TABLES `system_state` WRITE;
/*!40000 ALTER TABLE `system_state` DISABLE KEYS */;
INSERT INTO `system_state` VALUES (1,'NORMAL',NULL,'2025-11-03 13:10:23');
/*!40000 ALTER TABLE `system_state` ENABLE KEYS */;
UNLOCK TABLES;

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
-- Dumping data for table `trade_orders`
--

LOCK TABLES `trade_orders` WRITE;
/*!40000 ALTER TABLE `trade_orders` DISABLE KEYS */;
/*!40000 ALTER TABLE `trade_orders` ENABLE KEYS */;
UNLOCK TABLES;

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
-- Dumping data for table `users`
--

LOCK TABLES `users` WRITE;
/*!40000 ALTER TABLE `users` DISABLE KEYS */;
INSERT INTO `users` VALUES (2,'viewer','scrypt:32768:8:1$C8VzlKVrMS59cWT6$184b5af40225118f0e677d529a7d017a64560cf0c06ce6f8e56394f26fde382e276e6b84f954db952d7d37cede2e1140b294eec677260940ae111320f122eebf','viewer',1,'2025-10-09 06:34:30',NULL,0,NULL,1),(3,'user','scrypt:32768:8:1$C8VzlKVrMS59cWT6$184b5af40225118f0e677d529a7d017a64560cf0c06ce6f8e56394f26fde382e276e6b84f954db952d7d37cede2e1140b294eec677260940ae111320f122eebf','user',1,'2025-10-09 06:34:30',NULL,0,NULL,1),(4,'admin','scrypt:32768:8:1$cUlPJKIGYeOWzLbz$9574abcecf2c44cd5485adc9d4589619ade53a00f78493239c5660a9e8b92bcfa0a676d51b66b57ef78736d3f3b32a945e9f0421e7da0b70ad4bc91f106f95fd','admin',1,'2025-10-10 13:20:32','2026-02-05 09:37:20',0,NULL,1),(5,'testuser','scrypt:32768:8:1$xakVaPYWJQprFlqy$775e8f4e62d1666ebad965bfa4bed4a44a7ec737a69d44673524dd2b2cd888f3dcf41c96ca42b71b3c44c4b0d0102cc046af2a209da65c7f1a0703fd2f3c61ee','user',1,'2025-10-10 13:20:32','2025-10-10 05:23:38',0,NULL,1);
/*!40000 ALTER TABLE `users` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Temporary table structure for view `vw_holdings_realtime`
--

DROP TABLE IF EXISTS `vw_holdings_realtime`;
/*!50001 DROP VIEW IF EXISTS `vw_holdings_realtime`*/;
SET @saved_cs_client     = @@character_set_client;
SET character_set_client = utf8;
/*!50001 CREATE VIEW `vw_holdings_realtime` AS SELECT 
 1 AS `id`,
 1 AS `portfolio_id`,
 1 AS `etf_id`,
 1 AS `quantity`,
 1 AS `avg_cost`,
 1 AS `cost_value`,
 1 AS `last_rebalanced`,
 1 AS `created_at`,
 1 AS `updated_at`,
 1 AS `etf_code`,
 1 AS `etf_name`,
 1 AS `asset_class`,
 1 AS `current_price`,
 1 AS `target_weight`,
 1 AS `tolerance_lower`,
 1 AS `tolerance_upper`,
 1 AS `market_value`,
 1 AS `current_weight`,
 1 AS `unrealized_pnl`,
 1 AS `unrealized_pnl_percent`*/;
SET character_set_client = @saved_cs_client;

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
-- Dumping data for table `weight_history`
--

LOCK TABLES `weight_history` WRITE;
/*!40000 ALTER TABLE `weight_history` DISABLE KEYS */;
/*!40000 ALTER TABLE `weight_history` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Final view structure for view `vw_holdings_realtime`
--

/*!50001 DROP VIEW IF EXISTS `vw_holdings_realtime`*/;
/*!50001 SET @saved_cs_client          = @@character_set_client */;
/*!50001 SET @saved_cs_results         = @@character_set_results */;
/*!50001 SET @saved_col_connection     = @@collation_connection */;
/*!50001 SET character_set_client      = utf8 */;
/*!50001 SET character_set_results     = utf8 */;
/*!50001 SET collation_connection      = utf8_general_ci */;
/*!50001 CREATE ALGORITHM=UNDEFINED */
/*!50013 DEFINER=`maquant`@`%` SQL SECURITY DEFINER */
/*!50001 VIEW `vw_holdings_realtime` AS select 1 AS `id`,1 AS `portfolio_id`,1 AS `etf_id`,1 AS `quantity`,1 AS `avg_cost`,1 AS `cost_value`,1 AS `last_rebalanced`,1 AS `created_at`,1 AS `updated_at`,1 AS `etf_code`,1 AS `etf_name`,1 AS `asset_class`,1 AS `current_price`,1 AS `target_weight`,1 AS `tolerance_lower`,1 AS `tolerance_upper`,1 AS `market_value`,1 AS `current_weight`,1 AS `unrealized_pnl`,1 AS `unrealized_pnl_percent` */;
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

-- Dump completed on 2026-02-05 10:40:24

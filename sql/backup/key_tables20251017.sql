-- MySQL dump 10.13  Distrib 5.7.44, for Linux (x86_64)
--
-- Host: localhost    Database: maquant
-- ------------------------------------------------------
-- Server version	5.7.44-log

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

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
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `strategic_portfolios`
--

LOCK TABLES `strategic_portfolios` WRITE;
/*!40000 ALTER TABLE `strategic_portfolios` DISABLE KEYS */;
INSERT INTO `strategic_portfolios` VALUES (1,'进取型传子组合','为52岁的您构建的长期增长投资组合，计划持有8年以上，最终平稳交与下一代',300000.00,50000.00,8,288333.10,2727044.20,NULL,'2025-10-06 02:31:29','2025-10-17 11:02:57','MEDIUM','2025-10-12','2033-10-12','THRESHOLD','ACTIVE');
/*!40000 ALTER TABLE `strategic_portfolios` ENABLE KEYS */;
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
INSERT INTO `portfolio_holdings` VALUES (13,1,1,18600,4.7522,87289.80,0.3027,'2025-10-07 13:45:18','2025-10-17 11:02:57',-1101.1200,88390.92,-1.2457,NULL),(14,1,2,18500,3.2326,53927.50,0.1870,'2025-10-07 13:45:18','2025-10-17 11:02:57',-5875.6000,59803.10,-9.8249,NULL),(15,1,3,5900,7.5313,41972.60,0.1456,'2025-10-07 13:45:18','2025-10-17 11:02:57',-2462.0700,44434.67,-5.5409,NULL),(16,1,4,24600,1.8443,44452.20,0.1542,'2025-10-07 13:45:18','2025-10-17 11:02:57',-917.5800,45369.78,-2.0224,NULL),(17,1,5,18000,1.6443,28152.00,0.0976,'2025-10-07 13:45:18','2025-10-17 11:02:57',-1445.4000,29597.40,-4.8835,NULL),(18,1,6,200,134.2632,26985.20,0.0936,'2025-10-07 13:45:18','2025-10-17 11:02:57',132.5600,26852.64,0.4937,NULL);
/*!40000 ALTER TABLE `portfolio_holdings` ENABLE KEYS */;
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
INSERT INTO `strategic_etfs` VALUES (1,'510330.XSHG','沪深300ETF','A股大盘',0.3000,0.2500,0.3500,'组合压舱石，大盘价值','2025-10-06 02:31:29',4.6930,-0.0960,-2.0050,'2025-10-17 11:02:44',1,'CNY','MEDIUM','HIGH','system'),(2,'159915.XSHE','创业板ETF','A股成长',0.2000,0.1400,0.2600,'核心进攻点，小盘创新','2025-10-06 02:31:29',2.9150,-0.0990,-3.2850,'2025-10-17 11:02:34',1,'CNY','MEDIUM','HIGH','system'),(3,'510500.XSHG','中证500ETF','A股中盘',0.1500,0.1000,0.2000,'成长性补充，中盘成长','2025-10-06 02:31:29',7.1140,-0.2220,-3.0260,'2025-10-17 11:02:48',1,'CNY','MEDIUM','HIGH','system'),(4,'513100.XSHG','纳指ETF','全球科技',0.1500,0.0900,0.2100,'全球科技龙头，分散风险','2025-10-06 02:31:29',1.8070,-0.0310,-1.6870,'2025-10-17 11:02:57',1,'CNY','MEDIUM','HIGH','system'),(5,'159920.XSHE','恒生ETF','离岸中国',0.1000,0.0500,0.1500,'离岸中国，估值洼地','2025-10-06 02:31:29',1.5640,-0.0320,-2.0050,'2025-10-17 11:02:39',1,'CNY','MEDIUM','HIGH','system'),(6,'511260.XSHG','国债ETF','固收债券',0.1000,0.0700,0.1300,'稳定器，流动性来源','2025-10-06 02:31:29',134.9260,0.2120,0.1570,'2025-10-17 11:02:53',1,'CNY','MEDIUM','HIGH','system');
/*!40000 ALTER TABLE `strategic_etfs` ENABLE KEYS */;
UNLOCK TABLES;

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
INSERT INTO `cash_accounts` VALUES (1,1,'','CNY',5553.80,0.00,5553.80,'ACTIVE','2025-10-13 03:20:24','2025-10-13 14:36:46');
/*!40000 ALTER TABLE `cash_accounts` ENABLE KEYS */;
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
INSERT INTO `users` VALUES (2,'viewer','scrypt:32768:8:1$C8VzlKVrMS59cWT6$184b5af40225118f0e677d529a7d017a64560cf0c06ce6f8e56394f26fde382e276e6b84f954db952d7d37cede2e1140b294eec677260940ae111320f122eebf','viewer',1,'2025-10-09 06:34:30',NULL,0,NULL,1),(3,'user','scrypt:32768:8:1$C8VzlKVrMS59cWT6$184b5af40225118f0e677d529a7d017a64560cf0c06ce6f8e56394f26fde382e276e6b84f954db952d7d37cede2e1140b294eec677260940ae111320f122eebf','user',1,'2025-10-09 06:34:30',NULL,0,NULL,1),(4,'admin','scrypt:32768:8:1$cUlPJKIGYeOWzLbz$9574abcecf2c44cd5485adc9d4589619ade53a00f78493239c5660a9e8b92bcfa0a676d51b66b57ef78736d3f3b32a945e9f0421e7da0b70ad4bc91f106f95fd','admin',1,'2025-10-10 13:20:32','2025-10-17 09:41:56',0,NULL,1),(5,'testuser','scrypt:32768:8:1$xakVaPYWJQprFlqy$775e8f4e62d1666ebad965bfa4bed4a44a7ec737a69d44673524dd2b2cd888f3dcf41c96ca42b71b3c44c4b0d0102cc046af2a209da65c7f1a0703fd2f3c61ee','user',1,'2025-10-10 13:20:32','2025-10-10 05:23:38',0,NULL,1);
/*!40000 ALTER TABLE `users` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2025-10-17 11:07:00

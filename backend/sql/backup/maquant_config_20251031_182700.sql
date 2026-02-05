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
-- Dumping data for table `strategic_portfolios`
--

LOCK TABLES `strategic_portfolios` WRITE;
/*!40000 ALTER TABLE `strategic_portfolios` DISABLE KEYS */;
INSERT INTO `strategic_portfolios` VALUES (1,'进取型传子组合','为52岁的您构建的长期增长投资组合，计划持有8年以上，最终平稳交与下一代',300000.00,50000.00,8,302448.00,302448.00,NULL,'2025-10-06 02:31:29','2025-10-31 10:26:06','MEDIUM','2025-10-12','2033-10-12','THRESHOLD','ACTIVE',270000.00,'2025-10-31');
/*!40000 ALTER TABLE `strategic_portfolios` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Dumping data for table `strategic_etfs`
--

LOCK TABLES `strategic_etfs` WRITE;
/*!40000 ALTER TABLE `strategic_etfs` DISABLE KEYS */;
INSERT INTO `strategic_etfs` VALUES (1,'510330.XSHG','沪深300ETF','A股大盘',0.3000,0.2500,0.3500,'组合压舱石，大盘价值','2025-10-06 02:31:29',4.8270,-0.0680,-1.3890,'2025-10-31 10:25:54',1,'CNY','MEDIUM','HIGH','system'),(2,'159915.XSHE','创业板ETF','A股成长',0.2000,0.1400,0.2600,'核心进攻点，小盘创新','2025-10-06 02:31:29',3.1660,-0.0730,-2.2540,'2025-10-31 10:25:46',1,'CNY','MEDIUM','HIGH','system'),(3,'510500.XSHG','中证500ETF','A股中盘',0.1500,0.1000,0.2000,'成长性补充，中盘成长','2025-10-06 02:31:29',7.4360,-0.0610,-0.8140,'2025-10-31 10:25:58',1,'CNY','MEDIUM','HIGH','system'),(4,'513100.XSHG','纳指ETF','全球科技',0.1500,0.0900,0.2100,'全球科技龙头，分散风险','2025-10-06 02:31:29',1.9820,-0.0030,-0.1510,'2025-10-31 10:26:06',1,'CNY','MEDIUM','HIGH','system'),(5,'159920.XSHE','恒生ETF','离岸中国',0.1000,0.0500,0.1500,'离岸中国，估值洼地','2025-10-06 02:31:29',1.6030,-0.0110,-0.6820,'2025-10-31 10:25:50',1,'CNY','MEDIUM','HIGH','system'),(6,'511260.XSHG','国债ETF','固收债券',0.1000,0.0700,0.1300,'稳定器，流动性来源','2025-10-06 02:31:29',135.2870,0.0820,0.0610,'2025-10-31 10:26:02',1,'CNY','MEDIUM','HIGH','system');
/*!40000 ALTER TABLE `strategic_etfs` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Dumping data for table `risk_rules`
--

LOCK TABLES `risk_rules` WRITE;
/*!40000 ALTER TABLE `risk_rules` DISABLE KEYS */;
/*!40000 ALTER TABLE `risk_rules` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Dumping data for table `message_templates`
--

LOCK TABLES `message_templates` WRITE;
/*!40000 ALTER TABLE `message_templates` DISABLE KEYS */;
/*!40000 ALTER TABLE `message_templates` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Dumping data for table `investment_plans`
--

LOCK TABLES `investment_plans` WRITE;
/*!40000 ALTER TABLE `investment_plans` DISABLE KEYS */;
INSERT INTO `investment_plans` VALUES (1,1,'regular','2026-01-06',12500.00,NULL,'scheduled',NULL,'2025-10-06 02:31:29',NULL,1,NULL);
/*!40000 ALTER TABLE `investment_plans` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2025-10-31 18:30:15

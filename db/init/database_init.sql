/* ================================================================================
 *                          MaQuant 量化投资系统数据库初始化脚本
 * ================================================================================
 * 
 * 【文档信息】
 *   文件名: C3-数据库初始化.sql
 *   版本: 1.0.0
 *   生成日期: 2026-05-24
 *   所属系列: C系列 - 数据库相关文档
 * 
 * 【设计理念】
 *   本数据库设计遵循以下核心原则：
 *   1. 范式化设计：减少数据冗余，保证数据一致性
 *   2. 事务支持：所有关键操作支持事务回滚
 *   3. 索引优化：为高频查询字段创建适当索引
 *   4. 扩展性：预留字段便于未来功能扩展
 *   5. 业务对齐：表结构与《投资宪法》《网格投资策略》文档保持一致
 * 
 * 【业务模型】
 *   MaQuant 系统采用三层业务模型：
 *   ┌─────────────────────────────────────────┐
 *   │          表现层（API/前端）               │
 *   └─────────────────────────────────────────┘
 *                       ↓↑
 * ┌─────────────────────────────────────────┐
 * │        服务层（Services）                │
 * │  - config.py    : 战略配置服务          │
 * │  - portfolio.py : 组合管理服务          │
 * │  - rebalancing.py: 再平衡服务          │
 * │  - risk.py     : 风险管理服务          │
 * │  - signal.py   : 信号引擎服务          │
 * │  - grid.py     : 网格策略服务          │
 * │  - wechat.py   : 微信推送服务          │
 * └─────────────────────────────────────────┘
 *                       ↓↑
 * ┌─────────────────────────────────────────┐
 * │        数据层（Database）                │
 * │  - portfolios       : 投资组合表        │
 * │  - holdings         : 持仓明细表        │
 * │  - etfs             : ETF基础信息表     │
 * │  - strategic_configs: 战略配置表        │
 * │  - rebalancing_rules: 再平衡规则表      │
 * │  - grid_strategies  : 网格策略表        │
 * │  - risk_events      : 风险事件表        │
 * │  - drawdown_records: 回撤记录表        │
 * │  - trades           : 交易记录表        │
 * │  - grid_trades      : 网格交易表        │
 * │  - users            : 用户表            │
 * │  - operation_logs   : 操作日志表        │
 * │  - rebalancing_events: 再平衡事件表     │
 * └─────────────────────────────────────────┘
 * 
 * 【表结构概览】
 * 
 *   1. 投资组合核心表
 *      ├── portfolios        - 投资组合主表（组合基本信息、资金规模、状态）
 *      ├── holdings          - 持仓明细表（ETF持仓数量、成本、市值、权重）
 *      └── strategic_configs - 战略配置表（目标权重、容忍区间、资产角色）
 * 
 *   2. ETF基础信息表
 *      └── etfs             - ETF基础信息表（代码、名称、资产类别、实时价格）
 * 
 *   3. 策略配置表
 *      ├── rebalancing_rules - 再平衡规则表（阈值、季度、年度再平衡配置）
 *      └── grid_strategies  - 网格策略表（网格参数、资金、状态）
 * 
 *   4. 交易记录表
 *      ├── trades           - 交易记录表（买卖交易、费用、状态）
 *      └── grid_trades      - 网格交易表（网格档位、触发价格、方向）
 * 
 *   5. 风险管理表
 *      ├── risk_events      - 风险事件表（预警、安全阀、流动性事件）
 *      └── drawdown_records - 回撤记录表（回撤率、历史最高值）
 * 
 *   6. 系统辅助表
 *      ├── users            - 用户表（用户信息、角色、权限）
 *      ├── operation_logs   - 操作日志表（操作记录、审计追踪）
 *      └── rebalancing_events- 再平衡事件表（再平衡执行记录）
 * 
 * 【初始数据说明】
 * 
 *   本脚本包含以下初始数据，用于测试和演示：
 * 
 *   ETF配置（6条）:
 *   ├─ 510330.XSHG  沪深300ETF  权重20%  角色: 压舱石
 *   ├─ 159915.XSHE  创业板ETF   权重20%  角色: 进攻点
 *   ├─ 510500.XSHG  中证500ETF  权重15%  角色: 成长补充
 *   ├─ 513100.XSHG  纳指ETF     权重20%  角色: 全球科技
 *   ├─ 513500.XSHG  标普500ETF  权重15%  角色: 全球分散
 *   └─ 511260.XSHG  国债ETF     权重10%  角色: 稳定器
 * 
 *   投资组合配置:
 *   └─ 进取型传子组合
 *       ├─ 初始资金: 300,000元
 *       ├─ 投资期限: 8年
 *       ├─ 年度定投: 30,000元/季度
 *       ├─ 季度定投: 7,500元
 *       └─ 状态: ACTIVE
 * 
 *   再平衡规则（3条）:
 *   ├─ 阈值再平衡: 权重偏离超过容忍区间时触发
 *   ├─ 季度再平衡: 每季度第一个交易日执行
 *   └─ 年度再平衡: 每年1月第一个交易日执行
 * 
 *   网格策略（1条）:
 *   └─ 创业板ETF网格策略
 *       ├─ 总资金: 15,000元（占主组合约5%）
 *       ├─ 网格数量: 7档
 *       ├─ 价格区间: 1.8955 ~ 2.5645
 *       └─ 状态: ACTIVE
 * 
 *   回撤记录（3条）:
 *   └─ 2024年5月20-22日回撤数据
 *       └─ 最大回撤率: 7.7%
 * 
 *   风险事件（1条）:
 *   └─ 回撤预警事件
 *       ├─ 风险等级: YELLOW
 *       └─ 状态: TRIGGERED
 * 
 *   系统用户（2条）:
 *   ├─ admin: 系统管理员
 *   └─ user:  普通用户
 * 
 * ================================================================================
 *                                  使用说明
 * ================================================================================
 * 
 * 【适用场景】
 *   1. 新环境部署：首次安装系统时初始化数据库
 *   2. 数据库重置：清除现有数据，重新初始化
 *   3. 环境重建：Docker容器重建后恢复数据
 *   4. 测试环境：搭建测试环境时使用
 * 
 * 【前置条件】
 *   1. MySQL 8.0+ 已安装并运行
 *   2. 已创建数据库用户并授权
 *   3. 已创建 maquant 数据库（UTF8MB4 编码）
 *   4. 数据库连接信息已知（主机、端口、用户名、密码）
 * 
 * 【执行方法】
 * --------------------------------------------------------------------------------
 * 方法一：使用重定向输入（推荐）
 * --------------------------------------------------------------------------------
 *   # 标准格式
 *   mysql -u<用户名> -p<密码> <数据库名> < C3-数据库初始化.sql
 *   
 *   # Docker 容器环境示例
 *   docker exec -i maquant-mysql mysql -umaquant -pmaquant@lgh740729 maquant < C3-数据库初始化.sql
 *   
 *   # 本地环境示例
 *   mysql -umaquant -pmaquant@lgh740729 maquant < C3-数据库初始化.sql
 * 
 * --------------------------------------------------------------------------------
 * 方法二：管道方式执行
 * --------------------------------------------------------------------------------
 *   # 标准格式
 *   cat C3-数据库初始化.sql | mysql -u<用户名> -p<密码> <数据库名>
 *   
 *   # Docker 容器环境示例
 *   cat C3-数据库初始化.sql | docker exec -i maquant-mysql mysql -umaquant -pmaquant@lgh740729 maquant
 * 
 * --------------------------------------------------------------------------------
 * 方法三：完全重建数据库（破坏性操作）
 * --------------------------------------------------------------------------------
 *   # 警告：此操作会删除现有数据库！
 *   # 适用于需要完全重置的场景
 *   
 *   # Step 1: 删除并重建数据库
 *   mysql -u<用户名> -p<密码> -e "DROP DATABASE IF EXISTS maquant; CREATE DATABASE maquant CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
 *   
 *   # Step 2: 导入初始化脚本
 *   mysql -u<用户名> -p<密码> maquant < C3-数据库初始化.sql
 * 
 * --------------------------------------------------------------------------------
 * 方法四：在 MySQL 客户端中交互式执行
 * --------------------------------------------------------------------------------
 *   # 进入 MySQL 客户端
 *   mysql -u<用户名> -p<密码>
 *   
 *   # 选择数据库
 *   mysql> USE maquant;
 *   
 *   # 执行初始化脚本
 *   mysql> SOURCE /path/to/C3-数据库初始化.sql;
 * 
 * --------------------------------------------------------------------------------
 * 方法五：在 Docker 容器内执行
 * --------------------------------------------------------------------------------
 *   # 进入 MySQL 容器
 *   docker exec -it maquant-mysql bash
 *   
 *   # 在容器内执行
 *   mysql -umaquant -pmaquant@lgh740729 maquant < /path/to/C3-数据库初始化.sql
 * 
 * ================================================================================
 *                                  注意事项
 * ================================================================================
 * 
 * 【安全警告】
 *   ⚠️  执行前请备份重要数据！
 *   ⚠️  方法三会删除现有数据库，请谨慎使用！
 *   ⚠️  生产环境执行前请在测试环境验证！
 * 
 * 【执行前提】
 *   ✅  确保数据库字符集为 utf8mb4（支持中文和表情符号）
 *   ✅  确保 MySQL 用户具有 CREATE、DROP、INSERT、SELECT 等权限
 *   ✅  确保磁盘空间充足（脚本约 20KB）
 *   ✅  确保没有其他连接正在访问数据库表
 * 
 * 【执行验证】
 *   # 执行后验证表是否创建成功
 *   mysql -u<用户名> -p<密码> <数据库名> -e "SHOW TABLES;"
 *   
 *   # 验证数据是否插入成功
 *   mysql -u<用户名> -p<密码> <数据库名> -e "SELECT COUNT(*) FROM etfs;"
 *   
 *   # 运行测试脚本验证数据库
 *   docker exec maquant-backend python /app/test_database_fix.py
 * 
 * 【故障排查】
 *   1. 连接失败：检查用户名、密码、主机、端口是否正确
 *   2. 权限不足：检查用户权限是否包含必要的操作
 *   3. 字符集错误：确保数据库使用 utf8mb4 编码
 *   4. 表已存在：脚本使用 DROP TABLE IF EXISTS，会先删除再创建
 * 
 * 【性能说明】
 *   - 脚本执行时间：通常在 1-5 秒内完成
 *   - 适用环境：开发环境、测试环境、生产环境均可
 *   - 建议时机：系统首次部署、数据库迁移、环境重建时使用
 * 
 * ================================================================================
 *                                  数据库连接信息
 * ================================================================================
 * 
 * 【容器环境】
 *   - 容器名称: maquant-mysql
 *   - 主机端口: 3306
 *   - 数据库名: maquant
 *   - 用户名: maquant
 *   - 密码: maquant@lgh740729
 *   - 连接命令: docker exec -it maquant-mysql mysql -umaquant -pmaquant@lgh740729 maquant
 * 
 * 【本地环境】
 *   - 主机: localhost 或 127.0.0.1
 *   - 端口: 3306
 *   - 数据库名: maquant
 *   - 用户名: maquant
 *   - 密码: maquant@lgh740729
 *   - 连接命令: mysql -umaquant -pmaquant@lgh740729 maquant
 * 
 * 【远程环境】
 *   - 主机: <远程服务器IP>
 *   - 端口: 3306
 *   - 数据库名: maquant
 *   - 用户名: maquant
 *   - 密码: maquant@lgh740729
 *   - 连接命令: mysql -h<主机IP> -P3306 -umaquant -pmaquant@lgh740729 maquant
 * 
 * ================================================================================
 *                                  脚本结构说明
 * ================================================================================
 * 
 * 本脚本按照以下顺序执行：
 * 
 * 1. 【MySQL 配置初始化】
 *    - 设置字符集为 utf8mb4
 *    - 设置时区
 *    - 关闭外键检查和唯一性检查（加速导入）
 * 
 * 2. 【表结构定义】(13张表)
 *    - DROP TABLE IF EXISTS (删除已存在的表)
 *    - CREATE TABLE (创建新表)
 *    - 包含字段定义、主键、索引、外键约束
 * 
 * 3. 【初始数据插入】
 *    - INSERT INTO (插入测试数据)
 *    - 按依赖关系顺序插入
 *    - 包含 ETF、组合、持仓、配置等数据
 * 
 * 4. 【MySQL 配置恢复】
 *    - 恢复原始配置
 *    - 开启外键检查和唯一性检查
 * 
 * 脚本设计特点：
 *   - 支持幂等执行：可多次执行，每次结果一致
 *   - 自动清理：执行前会删除已存在的表
 *   - 事务安全：可结合事务使用
 *   - 向后兼容：预留字段便于扩展
 * 
 * ================================================================================
 *                                  相关文档
 * ================================================================================
 * 
 * 本文档属于 MaQuant 量化投资系统文档集的 C 系列（数据库相关）：
 * 
 *   C1-数据库设计.md      - 数据库设计理念、表结构说明
 *   C2-ER图分析.md       - 实体关系图、数据流分析
 *   C3-数据库初始化.sql   - 本文件，数据库初始化脚本
 * 
 * 相关业务文档：
 * 
 *   A1-投资宪法.md        - 战略资产配置、再平衡规则、风险管理
 *   A2-网格投资策略.md    - 网格策略运作机制、操作流程
 * 
 * ================================================================================
 *                                  版本历史
 * ================================================================================
 * 
 * 1.0.0 (2026-05-24)
 *    - 初始版本
 *    - 支持 13 张核心业务表
 *    - 包含完整初始数据
 *    - 支持多种执行方式
 * 
 * ================================================================================
 *                                  联系方式
 * ================================================================================
 * 
 * 系统名称: MaQuant 量化投资系统
 * 文档维护: 开发团队
 * 问题反馈: 通过项目管理平台提交 Issue
 * 
 * ================================================================================
 */

-- MySQL dump 10.13  Distrib 8.3.0, for Linux (x86_64)
--
-- Host: localhost    Database: maquant
-- ------------------------------------------------------
-- Server version	8.3.0

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `drawdown_records`
--

DROP TABLE IF EXISTS `drawdown_records`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `drawdown_records` (
  `id` int NOT NULL AUTO_INCREMENT COMMENT '记录ID',
  `portfolio_id` int NOT NULL COMMENT '组合ID',
  `record_date` date NOT NULL COMMENT '记录日期',
  `equity_assets_value` decimal(15,2) NOT NULL COMMENT '权益类资产市值',
  `equity_high_value` decimal(15,2) NOT NULL COMMENT '权益类资产历史最高值',
  `drawdown_percentage` decimal(5,4) NOT NULL COMMENT '回撤百分比',
  `market_condition` varchar(50) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '市场状况',
  `volume_condition` varchar(50) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '成交量状况',
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_portfolio_date` (`portfolio_id`,`record_date`),
  KEY `idx_drawdown_percentage` (`drawdown_percentage`),
  KEY `idx_record_date` (`record_date`),
  CONSTRAINT `drawdown_records_ibfk_1` FOREIGN KEY (`portfolio_id`) REFERENCES `portfolios` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='回撤记录表';
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `drawdown_records`
--

LOCK TABLES `drawdown_records` WRITE;
/*!40000 ALTER TABLE `drawdown_records` DISABLE KEYS */;
INSERT INTO `drawdown_records` VALUES (1,1,'2024-05-20',298560.00,320000.00,0.0670,'NORMAL',NULL,'2026-05-23 11:24:16'),(2,1,'2024-05-21',295420.00,320000.00,0.0770,'NORMAL',NULL,'2026-05-23 11:24:16'),(3,1,'2024-05-22',298560.00,320000.00,0.0670,'NORMAL',NULL,'2026-05-23 11:24:16');
/*!40000 ALTER TABLE `drawdown_records` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `etfs`
--

DROP TABLE IF EXISTS `etfs`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `etfs` (
  `id` int NOT NULL AUTO_INCREMENT COMMENT 'ETF ID',
  `etf_code` varchar(20) COLLATE utf8mb4_unicode_ci NOT NULL COMMENT 'ETF代码',
  `etf_name` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL COMMENT 'ETF名称',
  `asset_class` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '资产类别',
  `description` text COLLATE utf8mb4_unicode_ci COMMENT 'ETF描述',
  `exchange` varchar(10) COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '交易所',
  `currency` varchar(3) COLLATE utf8mb4_unicode_ci DEFAULT 'CNY' COMMENT '交易货币',
  `min_trade_unit` int DEFAULT '100' COMMENT '最小交易单位(手)',
  `fund_size` decimal(15,2) DEFAULT NULL COMMENT '基金规模(亿元)',
  `management_fee` decimal(5,4) DEFAULT NULL COMMENT '管理费率',
  `tracking_error` decimal(5,4) DEFAULT NULL COMMENT '跟踪误差',
  `is_active` tinyint(1) DEFAULT '1' COMMENT '是否活跃',
  `listing_date` date DEFAULT NULL COMMENT '上市日期',
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `updated_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  `current_price` decimal(10,4) DEFAULT NULL,
  `price_change` decimal(10,4) DEFAULT NULL,
  `change_percent` decimal(8,4) DEFAULT NULL,
  `last_price_update` timestamp NULL DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `etf_code` (`etf_code`),
  KEY `idx_etf_code` (`etf_code`),
  KEY `idx_asset_class` (`asset_class`)
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='ETF基础信息表';
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `etfs`
--

LOCK TABLES `etfs` WRITE;
/*!40000 ALTER TABLE `etfs` DISABLE KEYS */;
INSERT INTO `etfs` VALUES (1,'510330.XSHG','沪深300ETF','A股大盘','组合压舱石，大盘价值','XSHG','CNY',100,543.21,0.1500,NULL,1,'2012-05-04','2026-05-23 11:24:16','2026-05-24 02:31:29',5.1234,0.0200,0.3900,'2026-05-24 02:31:29'),(2,'159915.XSHE','创业板ETF','A股成长','核心进攻点，小盘创新','XSHE','CNY',100,128.76,0.1500,NULL,1,'2010-06-01','2026-05-23 11:24:16','2026-05-24 02:31:43',2.2300,-0.0500,-2.1900,'2026-05-24 02:31:43'),(3,'510500.XSHG','中证500ETF','A股中盘','成长性补充，中盘成长','XSHG','CNY',100,234.56,0.2000,NULL,1,'2013-02-06','2026-05-23 11:24:16','2026-05-24 02:31:29',7.1500,0.0800,1.1300,'2026-05-24 02:31:29'),(4,'513100.XSHG','纳指ETF','全球科技','全球科技龙头，分散风险','XSHG','CNY',100,89.34,0.8000,NULL,1,'2013-05-13','2026-05-23 11:24:16','2026-05-24 02:31:29',1.7800,0.0300,1.7200,'2026-05-24 02:31:29'),(5,'513500.XSHG','标普500ETF','全球宽基','美国核心资产，稳定收益','XSHG','CNY',100,67.89,0.8000,NULL,1,'2017-10-26','2026-05-23 11:24:16','2026-05-24 02:31:29',6.2300,0.0500,0.8100,'2026-05-24 02:31:29'),(6,'511260.XSHG','国债ETF','固定收益','组合稳定器与流动性来源','XSHG','CNY',100,156.78,0.1500,NULL,1,'2013-03-05','2026-05-23 11:24:16','2026-05-24 02:31:29',1.0000,0.0000,0.0000,'2026-05-24 02:31:29');
/*!40000 ALTER TABLE `etfs` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `grid_strategies`
--

DROP TABLE IF EXISTS `grid_strategies`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `grid_strategies` (
  `id` int NOT NULL AUTO_INCREMENT COMMENT '策略ID',
  `portfolio_id` int NOT NULL COMMENT '组合ID',
  `etf_id` int NOT NULL COMMENT 'ETF ID',
  `strategy_name` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '策略名称',
  `status` enum('ACTIVE','PAUSED','COMPLETED','BROKEN') COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT 'ACTIVE' COMMENT '策略状态',
  `grid_params` json NOT NULL COMMENT '网格参数(JSON)',
  `total_grid_capital` decimal(15,2) NOT NULL COMMENT '网格总资金',
  `current_cash_balance` decimal(15,2) NOT NULL COMMENT '当前现金余额',
  `current_position_value` decimal(15,2) NOT NULL COMMENT '当前持仓市值',
  `start_date` date NOT NULL COMMENT '开始日期',
  `end_date` date DEFAULT NULL COMMENT '结束日期',
  `last_trade_date` date DEFAULT NULL COMMENT '最后交易日期',
  `total_profit` decimal(15,2) DEFAULT '0.00' COMMENT '总收益',
  `trade_count` int DEFAULT '0' COMMENT '交易次数',
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `updated_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_portfolio_etf` (`portfolio_id`,`etf_id`),
  KEY `idx_status` (`status`),
  KEY `idx_start_date` (`start_date`),
  CONSTRAINT `grid_strategies_ibfk_1` FOREIGN KEY (`portfolio_id`) REFERENCES `portfolios` (`id`) ON DELETE CASCADE,
  CONSTRAINT `grid_strategies_ibfk_2` FOREIGN KEY (`etf_id`) REFERENCES `etfs` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='网格策略表';
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `grid_strategies`
--

LOCK TABLES `grid_strategies` WRITE;
/*!40000 ALTER TABLE `grid_strategies` DISABLE KEYS */;
INSERT INTO `grid_strategies` VALUES (1,1,2,'创业板ETF网格策略','ACTIVE','{\"grid_count\": 7, \"grid_amount\": 1500, \"lower_limit\": 1.8955, \"price_range\": 0.15, \"upper_limit\": 2.5645, \"current_price\": 2.23}',15000.00,6000.00,9000.00,'2024-03-01',NULL,NULL,0.00,0,'2026-05-23 11:24:16','2026-05-23 11:24:16');
/*!40000 ALTER TABLE `grid_strategies` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `grid_trades`
--

DROP TABLE IF EXISTS `grid_trades`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `grid_trades` (
  `id` int NOT NULL AUTO_INCREMENT COMMENT '交易ID',
  `grid_strategy_id` int NOT NULL COMMENT '网格策略ID',
  `trade_time` timestamp NOT NULL COMMENT '交易时间',
  `trade_type` enum('BUY','SELL') COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '交易类型',
  `trade_price` decimal(10,4) NOT NULL COMMENT '交易价格',
  `trade_quantity` decimal(15,4) NOT NULL COMMENT '交易数量',
  `trade_amount` decimal(15,2) NOT NULL COMMENT '交易金额',
  `grid_level` int NOT NULL COMMENT '网格档位',
  `trigger_price` decimal(10,4) NOT NULL COMMENT '触发价格',
  `trade_direction` enum('UP','DOWN') COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '交易方向',
  `profit_amount` decimal(15,2) DEFAULT '0.00' COMMENT '本次交易收益',
  `profit_percentage` decimal(8,4) DEFAULT '0.0000' COMMENT '本次交易收益率',
  `remarks` varchar(255) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '备注',
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  PRIMARY KEY (`id`),
  KEY `idx_grid_strategy_id` (`grid_strategy_id`),
  KEY `idx_trade_time` (`trade_time`),
  KEY `idx_trade_type` (`trade_type`),
  CONSTRAINT `grid_trades_ibfk_1` FOREIGN KEY (`grid_strategy_id`) REFERENCES `grid_strategies` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='网格交易记录表';
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `grid_trades`
--

LOCK TABLES `grid_trades` WRITE;
/*!40000 ALTER TABLE `grid_trades` DISABLE KEYS */;
/*!40000 ALTER TABLE `grid_trades` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `holdings`
--

DROP TABLE IF EXISTS `holdings`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `holdings` (
  `id` int NOT NULL AUTO_INCREMENT COMMENT '持仓ID',
  `portfolio_id` int NOT NULL COMMENT '组合ID',
  `etf_id` int NOT NULL COMMENT 'ETF ID',
  `quantity` decimal(15,4) NOT NULL DEFAULT '0.0000' COMMENT '持仓数量',
  `available_quantity` decimal(15,4) NOT NULL DEFAULT '0.0000' COMMENT '可交易数量',
  `avg_cost` decimal(10,4) NOT NULL DEFAULT '0.0000' COMMENT '平均成本',
  `total_cost` decimal(15,2) NOT NULL DEFAULT '0.00' COMMENT '总成本',
  `market_price` decimal(10,4) NOT NULL DEFAULT '0.0000' COMMENT '当前市价',
  `market_value` decimal(15,2) NOT NULL DEFAULT '0.00' COMMENT '市值',
  `current_weight` decimal(5,4) NOT NULL DEFAULT '0.0000' COMMENT '当前权重',
  `target_weight` decimal(5,4) NOT NULL DEFAULT '0.0000' COMMENT '目标权重',
  `weight_deviation` decimal(5,4) NOT NULL DEFAULT '0.0000' COMMENT '权重偏差',
  `unrealized_pnl` decimal(15,2) NOT NULL DEFAULT '0.00' COMMENT '未实现盈亏',
  `pnl_percentage` decimal(8,4) NOT NULL DEFAULT '0.0000' COMMENT '盈亏百分比',
  `is_grid_target` tinyint(1) DEFAULT '0' COMMENT '是否网格标的',
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `updated_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  `last_price_update` timestamp NULL DEFAULT NULL COMMENT '最后价格更新时间',
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_portfolio_etf` (`portfolio_id`,`etf_id`),
  KEY `etf_id` (`etf_id`),
  KEY `idx_weight_deviation` (`weight_deviation`),
  KEY `idx_is_grid_target` (`is_grid_target`),
  CONSTRAINT `holdings_ibfk_1` FOREIGN KEY (`portfolio_id`) REFERENCES `portfolios` (`id`) ON DELETE CASCADE,
  CONSTRAINT `holdings_ibfk_2` FOREIGN KEY (`etf_id`) REFERENCES `etfs` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='持仓明细表';
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `holdings`
--

-- 持仓数据（2026-05-25更新，使用真实成本数据）
-- INSERT INTO `holdings` VALUES (id, portfolio_id, etf_id, quantity, available_quantity, avg_cost, total_cost, market_price, market_value, current_weight, target_weight, weight_deviation, unrealized_pnl, pnl_percentage, is_grid_target, created_at, updated_at, last_price_update)
INSERT INTO `holdings` VALUES (1,1,1,13800.0000,13800.0000,4.6128,63656.64,5.1400,70932.00,0.1935,0.2000,0.0065,7275.36,0.1143,0,'2026-05-23 11:24:16','2026-05-25 22:55:22',NULL);
INSERT INTO `holdings` VALUES (2,1,2,19200.0000,19200.0000,3.2188,61800.96,4.0340,77452.80,0.2113,0.2000,0.0113,15651.84,0.2533,0,'2026-05-23 11:24:16','2026-05-25 22:55:22',NULL);
INSERT INTO `holdings` VALUES (3,1,3,6100.0000,6100.0000,7.4703,45568.83,8.7860,53594.60,0.1462,0.1500,0.0038,8025.77,0.1761,0,'2026-05-23 11:24:16','2026-05-25 22:55:22',NULL);
INSERT INTO `holdings` VALUES (4,1,4,35100.0000,35100.0000,1.8741,65780.91,2.2310,78308.10,0.2136,0.2000,0.0136,12527.19,0.1904,0,'2026-05-23 11:24:16','2026-05-25 22:55:22',NULL);
INSERT INTO `holdings` VALUES (5,1,5,21300.0000,21300.0000,2.4540,52270.20,2.5460,54229.80,0.1479,0.1500,0.0021,1959.60,0.0375,0,'2026-05-23 11:24:16','2026-05-25 22:55:22',NULL);
INSERT INTO `holdings` VALUES (6,1,6,200.0000,200.0000,132.7591,26551.82,135.5290,27105.80,0.0739,0.1000,0.0261,553.98,0.0209,0,'2026-05-23 11:24:16','2026-05-25 22:55:22',NULL);

--
-- Table structure for table `operation_logs`
--

DROP TABLE IF EXISTS `operation_logs`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `operation_logs` (
  `id` int NOT NULL AUTO_INCREMENT COMMENT '日志ID',
  `user_id` int DEFAULT NULL COMMENT '用户ID',
  `operation_type` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '操作类型',
  `operation_details` text COLLATE utf8mb4_unicode_ci COMMENT '操作详情',
  `target_type` varchar(50) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '目标类型',
  `target_id` int DEFAULT NULL COMMENT '目标ID',
  `ip_address` varchar(50) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT 'IP地址',
  `user_agent` text COLLATE utf8mb4_unicode_ci COMMENT '用户代理',
  `success` tinyint(1) DEFAULT '1' COMMENT '是否成功',
  `error_message` text COLLATE utf8mb4_unicode_ci COMMENT '错误信息',
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  PRIMARY KEY (`id`),
  KEY `idx_user_id` (`user_id`),
  KEY `idx_operation_type` (`operation_type`),
  KEY `idx_created_at` (`created_at`),
  CONSTRAINT `operation_logs_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='操作日志表';
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `operation_logs`
--

LOCK TABLES `operation_logs` WRITE;
/*!40000 ALTER TABLE `operation_logs` DISABLE KEYS */;
/*!40000 ALTER TABLE `operation_logs` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `portfolios`
--

DROP TABLE IF EXISTS `portfolios`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `portfolios` (
  `id` int NOT NULL AUTO_INCREMENT COMMENT '组合ID',
  `name` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '组合名称',
  `description` text COLLATE utf8mb4_unicode_ci COMMENT '组合描述',
  `initial_capital` decimal(15,2) NOT NULL DEFAULT '300000.00' COMMENT '初始资金(元)',
  `annual_investment` decimal(15,2) NOT NULL DEFAULT '30000.00' COMMENT '年度定投金额(元)',
  `quarterly_investment` decimal(15,2) NOT NULL DEFAULT '7500.00' COMMENT '季度定投金额(元)',
  `current_total_assets` decimal(15,2) DEFAULT '0.00' COMMENT '当前总资产',
  `equity_assets_value` decimal(15,2) DEFAULT '0.00' COMMENT '权益类资产市值',
  `cash_balance` decimal(15,2) DEFAULT '0.00' COMMENT '现金余额',
  `investment_horizon_years` int NOT NULL DEFAULT '8' COMMENT '投资期限(年)',
  `start_date` date NOT NULL COMMENT '开始日期',
  `expected_end_date` date DEFAULT NULL COMMENT '预计结束日期',
  `status` enum('ACTIVE','SUSPENDED','COMPLETED') COLLATE utf8mb4_unicode_ci DEFAULT 'ACTIVE' COMMENT '组合状态',
  `risk_level` enum('LOW','MEDIUM','HIGH') COLLATE utf8mb4_unicode_ci DEFAULT 'MEDIUM' COMMENT '风险等级',
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `updated_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  `created_by` varchar(50) COLLATE utf8mb4_unicode_ci DEFAULT 'system' COMMENT '创建人',
  `last_calculated` timestamp NULL DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `idx_status` (`status`),
  KEY `idx_risk_level` (`risk_level`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='投资组合表';
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `portfolios`
--

-- 投资组合数据（2026-05-25更新）
-- INSERT INTO `portfolios` VALUES (id, name, description, initial_capital, annual_investment, quarterly_investment, current_total_assets, equity_assets_value, cash_balance, investment_horizon_years, start_date, expected_end_date, status, risk_level, created_at, updated_at, created_by, last_calculated)
INSERT INTO `portfolios` VALUES (1,'进取型传子组合','为知天命之年的自己构建的长期增长投资组合，计划持有8年以上，最终平稳交予下一代',300000.00,30000.00,7500.00,366616.92,361623.10,4993.82,8,'2024-01-01',NULL,'ACTIVE','MEDIUM','2026-05-23 11:24:16','2026-05-25 22:55:22','system','2026-05-25 22:55:22');
UNLOCK TABLES;

--
-- Table structure for table `rebalancing_events`
--

DROP TABLE IF EXISTS `rebalancing_events`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `rebalancing_events` (
  `id` int NOT NULL AUTO_INCREMENT COMMENT '事件ID',
  `portfolio_id` int NOT NULL COMMENT '组合ID',
  `event_type` enum('THRESHOLD','QUARTERLY','ANNUAL','MANUAL') COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '事件类型',
  `trigger_reason` text COLLATE utf8mb4_unicode_ci COMMENT '触发原因',
  `target_weight_changes` json DEFAULT NULL COMMENT '目标权重变化(JSON)',
  `status` enum('PENDING','EXECUTING','COMPLETED','FAILED') COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT 'PENDING' COMMENT '状态',
  `execution_time` timestamp NULL DEFAULT NULL COMMENT '执行时间',
  `completed_time` timestamp NULL DEFAULT NULL COMMENT '完成时间',
  `total_trade_amount` decimal(15,2) DEFAULT '0.00' COMMENT '总交易金额',
  `trade_count` int DEFAULT '0' COMMENT '交易笔数',
  `notes` text COLLATE utf8mb4_unicode_ci COMMENT '备注',
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `updated_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  PRIMARY KEY (`id`),
  KEY `idx_portfolio_id` (`portfolio_id`),
  KEY `idx_event_type` (`event_type`),
  KEY `idx_status` (`status`),
  CONSTRAINT `rebalancing_events_ibfk_1` FOREIGN KEY (`portfolio_id`) REFERENCES `portfolios` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='再平衡事件表';
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `rebalancing_events`
--

LOCK TABLES `rebalancing_events` WRITE;
/*!40000 ALTER TABLE `rebalancing_events` DISABLE KEYS */;
/*!40000 ALTER TABLE `rebalancing_events` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `rebalancing_rules`
--

DROP TABLE IF EXISTS `rebalancing_rules`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `rebalancing_rules` (
  `id` int NOT NULL AUTO_INCREMENT COMMENT '规则ID',
  `portfolio_id` int NOT NULL COMMENT '组合ID',
  `rule_type` enum('THRESHOLD','QUARTERLY','ANNUAL','MANUAL') COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '规则类型',
  `rule_name` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '规则名称',
  `description` text COLLATE utf8mb4_unicode_ci COMMENT '规则描述',
  `rule_params` json DEFAULT NULL COMMENT '规则参数(JSON)',
  `priority` int NOT NULL DEFAULT '1' COMMENT '优先级',
  `is_active` tinyint(1) DEFAULT '1' COMMENT '是否启用',
  `execution_window_days` int DEFAULT '3' COMMENT '执行窗口期(天)',
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `updated_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_portfolio_rule_type` (`portfolio_id`,`rule_type`),
  KEY `idx_rule_type` (`rule_type`),
  KEY `idx_is_active` (`is_active`),
  CONSTRAINT `rebalancing_rules_ibfk_1` FOREIGN KEY (`portfolio_id`) REFERENCES `portfolios` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='再平衡规则表';
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `rebalancing_rules`
--

LOCK TABLES `rebalancing_rules` WRITE;
/*!40000 ALTER TABLE `rebalancing_rules` DISABLE KEYS */;
INSERT INTO `rebalancing_rules` VALUES (1,1,'THRESHOLD','阈值再平衡','当持仓权重偏离目标权重超过容忍区间时触发','{\"tolerance_factor\": 1.0}',1,1,3,'2026-05-23 11:24:16','2026-05-23 11:24:16'),(2,1,'QUARTERLY','季度再平衡','每季度第一个交易日执行','{\"day_of_month\": 1, \"month_offset\": 0}',1,1,3,'2026-05-23 11:24:16','2026-05-23 11:24:16'),(3,1,'ANNUAL','年度再平衡','每年1月第一个交易日执行','{\"month\": 1, \"day_of_month\": 1}',1,1,3,'2026-05-23 11:24:16','2026-05-23 11:24:16');
/*!40000 ALTER TABLE `rebalancing_rules` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `risk_events`
--

DROP TABLE IF EXISTS `risk_events`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `risk_events` (
  `id` int NOT NULL AUTO_INCREMENT COMMENT '事件ID',
  `portfolio_id` int NOT NULL COMMENT '组合ID',
  `event_type` enum('DRAWDOWN_WARNING','SAFETY_VALVE','LIQUIDITY_ALERT','MANUAL') COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '事件类型',
  `risk_level` enum('GREEN','YELLOW','ORANGE','RED') COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '风险等级',
  `trigger_condition` varchar(255) COLLATE utf8mb4_unicode_ci COMMENT '触发条件',
  `event_description` text COLLATE utf8mb4_unicode_ci COMMENT '事件描述',
  `recommended_action` text COLLATE utf8mb4_unicode_ci COMMENT '建议操作',
  `status` enum('TRIGGERED','ACKNOWLEDGED','RESOLVED') COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT 'TRIGGERED' COMMENT '状态',
  `trigger_time` timestamp NOT NULL COMMENT '触发时间',
  `resolved_time` timestamp NULL DEFAULT NULL COMMENT '解决时间',
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `updated_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  PRIMARY KEY (`id`),
  KEY `idx_portfolio_id` (`portfolio_id`),
  KEY `idx_event_type` (`event_type`),
  KEY `idx_risk_level` (`risk_level`),
  KEY `idx_status` (`status`),
  CONSTRAINT `risk_events_ibfk_1` FOREIGN KEY (`portfolio_id`) REFERENCES `portfolios` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='风险事件表';
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `risk_events`
--

LOCK TABLES `risk_events` WRITE;
/*!40000 ALTER TABLE `risk_events` DISABLE KEYS */;
INSERT INTO `risk_events` VALUES (1,1,'DRAWDOWN_WARNING','YELLOW','回撤率达到7.7%','组合回撤达到警戒水平，触发黄色预警','密切监控，准备调整仓位','TRIGGERED','2026-05-23 11:24:16',NULL,'2026-05-23 11:24:16','2026-05-23 11:24:16');
/*!40000 ALTER TABLE `risk_events` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `strategic_configs`
--

DROP TABLE IF EXISTS `strategic_configs`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `strategic_configs` (
  `id` int NOT NULL AUTO_INCREMENT COMMENT '配置ID',
  `portfolio_id` int NOT NULL COMMENT '组合ID',
  `etf_id` int NOT NULL COMMENT 'ETF ID',
  `target_weight` decimal(5,4) NOT NULL COMMENT '目标权重',
  `tolerance_min` decimal(5,4) NOT NULL COMMENT '容忍下限',
  `tolerance_max` decimal(5,4) NOT NULL COMMENT '容忍上限',
  `asset_role` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '资产角色',
  `risk_category` enum('LOW','MEDIUM','HIGH') COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '风险类别',
  `volatility` decimal(5,4) DEFAULT '0.2000' COMMENT '历史波动率',
  `rebalancing_priority` int NOT NULL DEFAULT '1' COMMENT '再平衡优先级',
  `allow_auto_rebalancing` tinyint(1) DEFAULT '1' COMMENT '允许自动再平衡',
  `effective_date` date NOT NULL COMMENT '生效日期',
  `expiration_date` date DEFAULT NULL COMMENT '失效日期',
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `updated_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_portfolio_etf_date` (`portfolio_id`,`etf_id`,`effective_date`),
  KEY `etf_id` (`etf_id`),
  KEY `idx_effective_date` (`effective_date`),
  CONSTRAINT `strategic_configs_ibfk_1` FOREIGN KEY (`portfolio_id`) REFERENCES `portfolios` (`id`) ON DELETE CASCADE,
  CONSTRAINT `strategic_configs_ibfk_2` FOREIGN KEY (`etf_id`) REFERENCES `etfs` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='战略配置表';
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `strategic_configs`
--

LOCK TABLES `strategic_configs` WRITE;
/*!40000 ALTER TABLE `strategic_configs` DISABLE KEYS */;
INSERT INTO `strategic_configs` VALUES 
(1,1,1,0.2000,0.1500,0.2500,'压舱石','MEDIUM',0.2200,1,1,'2024-01-01',NULL,'2026-05-23 11:24:16','2026-05-23 11:24:16'),
(2,1,2,0.2000,0.1400,0.2600,'进攻点','HIGH',0.3000,1,1,'2024-01-01',NULL,'2026-05-23 11:24:16','2026-05-23 11:24:16'),
(3,1,3,0.1500,0.1000,0.2000,'成长补充','MEDIUM',0.2400,1,1,'2024-01-01',NULL,'2026-05-23 11:24:16','2026-05-23 11:24:16'),
(4,1,4,0.2000,0.1400,0.2600,'全球科技','HIGH',0.2400,1,1,'2024-01-01',NULL,'2026-05-23 11:24:16','2026-05-23 11:24:16'),
(5,1,5,0.1500,0.1000,0.2000,'全球分散','MEDIUM',0.1800,1,1,'2024-01-01',NULL,'2026-05-23 11:24:16','2026-05-23 11:24:16'),
(6,1,6,0.1000,0.0700,0.1300,'稳定器','LOW',0.0300,1,1,'2024-01-01',NULL,'2026-05-23 11:24:16','2026-05-23 11:24:16');
/*!40000 ALTER TABLE `strategic_configs` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `trades`
--

DROP TABLE IF EXISTS `trades`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `trades` (
  `id` int NOT NULL AUTO_INCREMENT COMMENT '交易ID',
  `portfolio_id` int NOT NULL COMMENT '组合ID',
  `etf_id` int NOT NULL COMMENT 'ETF ID',
  `trade_time` timestamp NOT NULL COMMENT '交易时间',
  `trade_type` enum('BUY','SELL') COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '交易类型',
  `trade_price` decimal(10,4) NOT NULL COMMENT '交易价格',
  `trade_quantity` decimal(15,4) NOT NULL COMMENT '交易数量',
  `trade_amount` decimal(15,2) NOT NULL COMMENT '交易金额',
  `trade_fee` decimal(10,2) DEFAULT '0.00' COMMENT '交易费用',
  `trade_tax` decimal(10,2) DEFAULT '0.00' COMMENT '交易税费',
  `order_id` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '订单ID',
  `trade_status` enum('PENDING','FILLED','CANCELLED','PARTIAL') COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT 'PENDING' COMMENT '交易状态',
  `trade_source` enum('MANUAL','AUTO_REBALANCE','GRID','RISK_MANAGEMENT') COLLATE utf8mb4_unicode_ci DEFAULT 'MANUAL' COMMENT '交易来源',
  `remarks` varchar(255) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '备注',
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `updated_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  PRIMARY KEY (`id`),
  KEY `idx_portfolio_id` (`portfolio_id`),
  KEY `idx_etf_id` (`etf_id`),
  KEY `idx_trade_time` (`trade_time`),
  KEY `idx_trade_type` (`trade_type`),
  KEY `idx_trade_status` (`trade_status`),
  CONSTRAINT `trades_ibfk_1` FOREIGN KEY (`portfolio_id`) REFERENCES `portfolios` (`id`) ON DELETE CASCADE,
  CONSTRAINT `trades_ibfk_2` FOREIGN KEY (`etf_id`) REFERENCES `etfs` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='交易记录表';
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `trades`
--

LOCK TABLES `trades` WRITE;
/*!40000 ALTER TABLE `trades` DISABLE KEYS */;
/*!40000 ALTER TABLE `trades` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `users`
--

DROP TABLE IF EXISTS `users`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `users` (
  `id` int NOT NULL AUTO_INCREMENT COMMENT '用户ID',
  `username` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '用户名',
  `email` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '邮箱',
  `password_hash` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '密码哈希',
  `salt` varchar(64) COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '密码盐值',
  `full_name` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '全名',
  `role` enum('ADMIN','USER','VIEWER') COLLATE utf8mb4_unicode_ci DEFAULT 'USER' COMMENT '用户角色',
  `is_active` tinyint(1) DEFAULT '1' COMMENT '是否激活',
  `last_login_at` timestamp NULL DEFAULT NULL COMMENT '最后登录时间',
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `updated_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`),
  UNIQUE KEY `email` (`email`),
  KEY `idx_username` (`username`),
  KEY `idx_email` (`email`),
  KEY `idx_role` (`role`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='用户表';
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `users`
--

LOCK TABLES `users` WRITE;
/*!40000 ALTER TABLE `users` DISABLE KEYS */;
INSERT INTO `users` VALUES (1,'admin','admin@maquant.com','$2b$12$EixZaYbB.rK4fl8x2q7Meu6Q6D2V5fF5Q5Q5Q5Q5Q5Q5Q5Q5Q','somesaltvalue','系统管理员','ADMIN',1,NULL,'2026-05-23 11:24:16','2026-05-23 11:24:16'),(2,'user','user@maquant.com','$2b$12$EixZaYbB.rK4fl8x2q7Meu6Q6D2V5fF5Q5Q5Q5Q5Q5Q5Q5Q5Q','othersaltvalue','普通用户','USER',1,NULL,'2026-05-23 11:24:16','2026-05-23 11:24:16');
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

-- Dump completed on 2026-05-24 10:40:16

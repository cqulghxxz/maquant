"""
配置管理服务 - 战略资产配置

功能说明：
- 从数据库读取投资组合的战略资产配置
- 管理ETF的目标权重、波动率、资产类别
- 计算动态容忍区间（基于波动率）

数据来源：
- strategic_configs表：目标权重、容忍区间、资产角色
- etfs表：ETF代码、名称、资产类别

使用方法：
    config = StrategicConfig(portfolio_id=1)
    assets = config.get_strategic_assets()
    tolerance = config.calculate_dynamic_tolerance()
"""

from decimal import Decimal, ROUND_UP, ROUND_DOWN
from typing import List, Dict
from enum import Enum
import logging

logger = logging.getLogger(__name__)

# 容忍区间计算精度（百分比，取整到1%）
TOLERANCE_PRECISION = Decimal('0.01')


class ETFCategory(Enum):
    """
    ETF资产类别枚举

    用于分类不同类型的ETF资产：
    - CHINA_A: A股大盘
    - CHINA_GROWTH: A股成长
    - US_TECH: 美国科技
    - US_BROAD: 美国宽基
    - BOND_CASH: 债券/现金
    """
    CHINA_A = "CHINA_A"
    CHINA_GROWTH = "CHINA_GROWTH"
    US_TECH = "US_TECH"
    US_BROAD = "US_BROAD"
    BOND_CASH = "BOND_CASH"


class StrategicAsset:
    """
    单个战略资产配置

    Attributes:
        etf_code: ETF代码（如 510330.XSHG）
        etf_name: ETF名称（如 沪深300ETF）
        asset_category: 资产类别（ETFCategory枚举）
        target_weight: 目标权重（Decimal）
        volatility: 历史波动率（Decimal）
        role: 资产角色说明（如 压舱石、进攻点）
    """
    def __init__(self, etf_code: str, etf_name: str, category: ETFCategory,
                 target_weight: Decimal, vol: Decimal, role: str):
        self.etf_code = etf_code
        self.etf_name = etf_name
        self.asset_category = category
        self.target_weight = target_weight
        self.volatility = vol
        self.role = role


class StrategicConfig:
    """
    战略资产配置管理器

    从数据库加载并管理投资组合的战略资产配置。

    Attributes:
        portfolio_id: 投资组合ID（默认1）
        K_FACTOR: 风险系数（用于计算容忍区间，默认1.0）

    Usage:
        # 获取单个组合配置
        config = StrategicConfig(portfolio_id=1)
        assets = config.get_strategic_assets()

        # 计算容忍区间
        tolerance = config.calculate_dynamic_tolerance()

        # 获取特定ETF配置
        asset = config.get_asset_by_code('510330.XSHG')
    """

    K_FACTOR = Decimal('1.0')

    def __init__(self, portfolio_id: int = 1):
        """
        初始化战略配置管理器

        Args:
            portfolio_id: 投资组合ID，默认为1
        """
        self.portfolio_id = portfolio_id
        self._assets: List[StrategicAsset] = []
        self._load_from_db()

    def _load_from_db(self):
        """
        从数据库加载战略配置

        从strategic_configs和etfs表读取配置数据，
        构建StrategicAsset对象列表。
        """
        from .database import get_db_connection

        try:
            connection = get_db_connection()
            if not connection:
                raise Exception("数据库连接失败")

            cursor = connection.cursor(dictionary=True)

            # 获取战略配置（包含波动率）
            cursor.execute("""
                SELECT e.etf_code, e.etf_name, e.asset_class,
                       sc.target_weight, sc.asset_role, sc.volatility
                FROM strategic_configs sc
                JOIN etfs e ON sc.etf_id = e.id
                WHERE sc.portfolio_id = %s
                ORDER BY sc.target_weight DESC
            """, (self.portfolio_id,))

            rows = cursor.fetchall()

            if not rows:
                raise Exception(f"找不到组合 {self.portfolio_id} 的战略配置")

            # 构建资产列表
            self._assets = []
            # 中文类别 -> 枚举 映射
            category_map = {
                'A股大盘': ETFCategory.CHINA_A,
                'A股成长': ETFCategory.CHINA_GROWTH,
                'A股中盘': ETFCategory.CHINA_A,  # 中证500归入中国资产
                '全球科技': ETFCategory.US_TECH,
                '全球宽基': ETFCategory.US_BROAD,
                '固定收益': ETFCategory.BOND_CASH,
            }
            for row in rows:
                # 解析资产类别（中文映射）
                category = category_map.get(row['asset_class'], ETFCategory.BOND_CASH)

                # 从数据库读取波动率
                volatility = Decimal(str(row['volatility'])) if row['volatility'] else Decimal('0.2')

                self._assets.append(StrategicAsset(
                    etf_code=row['etf_code'],
                    etf_name=row['etf_name'],
                    category=category,
                    target_weight=Decimal(str(row['target_weight'])),
                    vol=volatility,
                    role=row['asset_role'] or ''
                ))

            cursor.close()
            connection.close()
            logger.info(f"✅ 从数据库加载战略配置: {len(self._assets)} 只ETF")

        except Exception as e:
            logger.error(f"❌ 加载战略配置失败: {e}")
            raise

    def get_strategic_assets(self) -> List[StrategicAsset]:
        """获取所有战略资产"""
        return self._assets

    def calculate_dynamic_tolerance(self) -> Dict[str, Dict]:
        """计算动态容忍区间（偏离度向上取整到整数百分比）"""
        result = {}
        for asset in self._assets:
            if asset.asset_category == ETFCategory.BOND_CASH:
                deviation = Decimal('0.03')
            else:
                deviation = (self.K_FACTOR * asset.target_weight * asset.volatility).quantize(
                    TOLERANCE_PRECISION, rounding=ROUND_UP
                )
            # tolerance_min 向下取整，tolerance_max 向上取整
            result[asset.etf_code] = {
                'deviation': deviation,
                'weight_min': (asset.target_weight - deviation).quantize(TOLERANCE_PRECISION, rounding=ROUND_DOWN),
                'weight_max': (asset.target_weight + deviation).quantize(TOLERANCE_PRECISION, rounding=ROUND_UP),
            }
        return result

    def get_asset_by_code(self, code: str) -> StrategicAsset:
        """根据代码获取资产"""
        for asset in self._assets:
            if asset.etf_code == code:
                return asset
        return None

    def update_volatility(self, etf_code: str, volatility: Decimal) -> bool:
        """
        更新波动率并同步更新容忍区间
        
        Args:
            etf_code: ETF代码
            volatility: 新波动率值
        
        Returns:
            bool: 更新是否成功
        """
        from .database import get_db_connection
        
        try:
            connection = get_db_connection()
            if not connection:
                return False
            
            cursor = connection.cursor(dictionary=True)
            
            # 1. 获取该ETF的目标权重
            cursor.execute("""
                SELECT sc.id, sc.target_weight, e.asset_class
                FROM strategic_configs sc
                JOIN etfs e ON sc.etf_id = e.id
                WHERE sc.etf_id = (
                    SELECT id FROM etfs WHERE etf_code = %s
                ) AND sc.portfolio_id = %s
            """, (etf_code, self.portfolio_id))
            row = cursor.fetchone()
            
            if not row:
                cursor.close()
                connection.close()
                return False
            
            # 2. 计算容忍区间（偏离度向上取整到整数百分比）
            target_weight = Decimal(str(row['target_weight']))
            # 国债类使用固定容忍度
            if row['asset_class'] == '固定收益':
                deviation = Decimal('0.03')
            else:
                deviation = (self.K_FACTOR * target_weight * volatility).quantize(
                    TOLERANCE_PRECISION, rounding=ROUND_UP
                )
            
            # tolerance_min 向下取整（偏离度对下限的影响取保守值）
            # tolerance_max 向上取整（偏离度对上限的影响取保守值）
            tolerance_min = (target_weight - deviation).quantize(TOLERANCE_PRECISION, rounding=ROUND_DOWN)
            tolerance_max = (target_weight + deviation).quantize(TOLERANCE_PRECISION, rounding=ROUND_UP)
            
            # 3. 更新波动率和容忍区间
            cursor.execute("""
                UPDATE strategic_configs
                SET volatility = %s, tolerance_min = %s, tolerance_max = %s
                WHERE etf_id = (SELECT id FROM etfs WHERE etf_code = %s)
                AND portfolio_id = %s
            """, (volatility, tolerance_min, tolerance_max, etf_code, self.portfolio_id))
            
            connection.commit()
            cursor.close()
            connection.close()
            
            logger.info(f"✅ 更新波动率: {etf_code} = {volatility}, 容忍区间: [{tolerance_min}, {tolerance_max}]")
            return True
            
        except Exception as e:
            logger.error(f"❌ 更新波动率失败: {e}")
            return False

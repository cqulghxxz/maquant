"""
配置管理 - 战略资产配置（从数据库读取）
"""

from decimal import Decimal
from typing import List, Dict
from enum import Enum
import logging

logger = logging.getLogger(__name__)


class ETFCategory(Enum):
    """ETF资产类别"""
    CHINA_A = "CHINA_A"
    CHINA_GROWTH = "CHINA_GROWTH"
    US_TECH = "US_TECH"
    US_BROAD = "US_BROAD"
    BOND_CASH = "BOND_CASH"


class StrategicAsset:
    """战略资产配置"""
    def __init__(self, etf_code: str, etf_name: str, category: ETFCategory,
                 target_weight: Decimal, vol: Decimal, role: str):
        self.etf_code = etf_code
        self.etf_name = etf_name
        self.asset_category = category
        self.target_weight = target_weight
        self.volatility = vol
        self.role = role


class StrategicConfig:
    """战略资产配置管理器（从数据库读取）"""

    K_FACTOR = Decimal('1.0')

    def __init__(self, portfolio_id: int = 1):
        self.portfolio_id = portfolio_id
        self._assets: List[StrategicAsset] = []
        self._load_from_db()

    def _load_from_db(self):
        """从数据库加载战略配置"""
        from .database import get_db_connection

        try:
            connection = get_db_connection()
            if not connection:
                raise Exception("数据库连接失败")

            cursor = connection.cursor(dictionary=True)

            # 获取战略配置（根据实际表名调整）
            cursor.execute("""
                SELECT e.etf_code, e.etf_name, e.asset_class,
                       sc.target_weight, sc.asset_role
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
                '全球科技': ETFCategory.US_TECH,
                '全球宽基': ETFCategory.US_BROAD,
                '固定收益': ETFCategory.BOND_CASH,
            }
            # 默认波动率映射
            default_vol = {
                '510330.XSHG': Decimal('0.22'),
                '159915.XSHE': Decimal('0.30'),
                '510500.XSHG': Decimal('0.24'),
                '513100.XSHG': Decimal('0.24'),
                '513500.XSHG': Decimal('0.18'),
                '511260.XSHG': Decimal('0.03'),
            }
            for row in rows:
                # 解析资产类别（中文映射）
                category = category_map.get(row['asset_class'], ETFCategory.BOND_CASH)

                volatility = default_vol.get(row['etf_code'], Decimal('0.2'))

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
        """计算动态容忍区间"""
        result = {}
        for asset in self._assets:
            if asset.asset_category == ETFCategory.BOND_CASH:
                deviation = Decimal('0.03')
            else:
                deviation = self.K_FACTOR * asset.target_weight * asset.volatility
            result[asset.etf_code] = {
                'deviation': deviation,
                'weight_min': asset.target_weight - deviation,
                'weight_max': asset.target_weight + deviation,
            }
        return result

    def get_asset_by_code(self, code: str) -> StrategicAsset:
        """根据代码获取资产"""
        for asset in self._assets:
            if asset.etf_code == code:
                return asset
        return None

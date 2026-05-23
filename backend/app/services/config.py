"""
配置管理 - 战略资产配置
"""

from decimal import Decimal
from typing import List, Dict
from enum import Enum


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
    """战略资产配置管理器"""
    
    K_FACTOR = Decimal('1.0')
    
    # 波动率数据
    VOLATILITY = {
        '510330.XSHG': Decimal('0.22'),
        '159915.XSHE': Decimal('0.30'),
        '510500.XSHG': Decimal('0.24'),
        '513100.XSHG': Decimal('0.24'),
        '513500.XSHG': Decimal('0.18'),
        '511260.XSHG': Decimal('0.03'),
    }
    
    # 战略资产配置
    ASSETS = [
        StrategicAsset('510330.XSHG', '沪深300ETF', ETFCategory.CHINA_A,
                       Decimal('0.20'), Decimal('0.22'), '中国核心压舱石'),
        StrategicAsset('159915.XSHE', '创业板ETF', ETFCategory.CHINA_GROWTH,
                       Decimal('0.20'), Decimal('0.30'), '核心进攻点'),
        StrategicAsset('510500.XSHG', '中证500ETF', ETFCategory.CHINA_GROWTH,
                       Decimal('0.15'), Decimal('0.24'), '成长性补充'),
        StrategicAsset('513100.XSHG', '纳指ETF', ETFCategory.US_TECH,
                       Decimal('0.20'), Decimal('0.24'), '美国科技'),
        StrategicAsset('513500.XSHG', '标普500ETF', ETFCategory.US_BROAD,
                       Decimal('0.15'), Decimal('0.18'), '美国宽基'),
        StrategicAsset('511260.XSHG', '国债ETF', ETFCategory.BOND_CASH,
                       Decimal('0.10'), Decimal('0.03'), '国债/现金'),
    ]
    
    def get_strategic_assets(self) -> List[StrategicAsset]:
        """获取所有战略资产"""
        return self.ASSETS
    
    def calculate_dynamic_tolerance(self) -> Dict[str, Dict]:
        """计算动态容忍区间"""
        result = {}
        for asset in self.ASSETS:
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
        for asset in self.ASSETS:
            if asset.etf_code == code:
                return asset
        return None

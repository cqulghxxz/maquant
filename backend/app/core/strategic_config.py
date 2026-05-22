# app/core/strategic_config.py
"""
战略资产配置 - 投资宪法V3.3核心配置
基于《投资宪法与执行手册V3.3》第一章定义
"""

from decimal import Decimal
from typing import List, Dict, Any
from dataclasses import dataclass
from enum import Enum

class ETFCategory(Enum):
    """ETF资产类别"""
    CHINA_A = "CHINA_A"           # A股
    CHINA_GROWTH = "CHINA_GROWTH" # 中国成长
    US_TECH = "US_TECH"           # 美国科技
    US_BROAD = "US_BROAD"         # 美国宽基
    BOND_CASH = "BOND_CASH"       # 国债/现金

@dataclass
class StrategicAsset:
    """战略资产配置定义"""
    etf_code: str           # ETF代码
    etf_name: str           # ETF名称
    asset_category: ETFCategory  # 资产类别
    target_weight: Decimal  # 目标权重
    weight_min: Decimal     # 容忍区间下限
    weight_max: Decimal     # 容忍区间上限
    volatility: Decimal     # 年化波动率 (用于动态区间计算)
    role: str              # 角色说明

class StrategicConfig:
    """战略资产配置管理器"""

    # 2026年度K值配置 (默认为1.0)
    K_FACTOR = Decimal('1.0')

    # 波动率数据 (2026年度，年化波动率)
    VOLATILITY_DATA = {
        '510330.XSHG': Decimal('0.22'),   # 沪深300: 22%
        '159915.XSHE': Decimal('0.30'),   # 创业板: 30%
        '510500.XSHG': Decimal('0.24'),   # 中证500: 24%
        '513100.XSHG': Decimal('0.24'),   # 纳指100: 24%
        '513500.XSHG': Decimal('0.18'),   # 标普500: 18%
        '511260.XSHG': Decimal('0.03'),   # 国债: 3%
    }

    # 战略资产配置列表 (V3.3版本)
    STRATEGIC_ASSETS: List[StrategicAsset] = [
        StrategicAsset(
            etf_code='510330.XSHG',
            etf_name='沪深300ETF',
            asset_category=ETFCategory.CHINA_A,
            target_weight=Decimal('0.20'),
            weight_min=Decimal('0.14'),
            weight_max=Decimal('0.26'),
            volatility=Decimal('0.22'),
            role='中国核心压舱石，大盘价值'
        ),
        StrategicAsset(
            etf_code='159915.XSHE',
            etf_name='创业板ETF',
            asset_category=ETFCategory.CHINA_GROWTH,
            target_weight=Decimal('0.20'),
            weight_min=Decimal('0.12'),
            weight_max=Decimal('0.28'),
            volatility=Decimal('0.30'),
            role='核心进攻点，AI硬件+创新'
        ),
        StrategicAsset(
            etf_code='510500.XSHG',
            etf_name='中证500ETF',
            asset_category=ETFCategory.CHINA_GROWTH,
            target_weight=Decimal('0.15'),
            weight_min=Decimal('0.09'),
            weight_max=Decimal('0.21'),
            volatility=Decimal('0.24'),
            role='成长性补充，AI基础层'
        ),
        StrategicAsset(
            etf_code='513100.XSHG',
            etf_name='纳指ETF',
            asset_category=ETFCategory.US_TECH,
            target_weight=Decimal('0.20'),
            weight_min=Decimal('0.12'),
            weight_max=Decimal('0.28'),
            volatility=Decimal('0.24'),
            role='全球科技龙头，AI算力+模型'
        ),
        StrategicAsset(
            etf_code='513500.XSHG',
            etf_name='标普500ETF',
            asset_category=ETFCategory.US_BROAD,
            target_weight=Decimal('0.15'),
            weight_min=Decimal('0.12'),
            weight_max=Decimal('0.18'),
            volatility=Decimal('0.18'),
            role='美国均衡稳健，全球化利润'
        ),
        StrategicAsset(
            etf_code='511260.XSHG',
            etf_name='国债ETF/现金',
            asset_category=ETFCategory.BOND_CASH,
            target_weight=Decimal('0.10'),
            weight_min=Decimal('0.07'),
            weight_max=Decimal('0.13'),
            volatility=Decimal('0.03'),
            role='组合稳定器与流动性来源'
        ),
    ]

    # 权益类ETF列表 (用于回撤计算)
    EQUITY_ETF_CODES = ['510330.XSHG', '159915.XSHE', '510500.XSHG', '513100.XSHG', '513500.XSHG']

    # 国别分布
    CHINA_WEIGHT = Decimal('0.55')  # 中国55%
    US_WEIGHT = Decimal('0.35')     # 美国35%
    CASH_WEIGHT = Decimal('0.10')   # 现金10%

    @classmethod
    def get_strategic_assets(cls) -> List[StrategicAsset]:
        """获取所有战略资产配置"""
        return cls.STRATEGIC_ASSETS

    @classmethod
    def get_asset_by_code(cls, etf_code: str) -> StrategicAsset:
        """根据代码获取资产配置"""
        for asset in cls.STRATEGIC_ASSETS:
            if asset.etf_code == etf_code:
                return asset
        return None

    @classmethod
    def get_strategic_assets_dict(cls) -> Dict[str, StrategicAsset]:
        """获取以代码为键的字典"""
        return {asset.etf_code: asset for asset in cls.STRATEGIC_ASSETS}

    @classmethod
    def calculate_dynamic_tolerance(cls, k_factor: Decimal = None) -> Dict[str, Dict[str, Decimal]]:
        """
        动态计算容忍区间 (基于K倍标准差公式)
        V3.3采用简化公式: 容忍区间 = 目标权重 ± K × (目标权重 × 年化波动率)

        Args:
            k_factor: K值，默认为cls.K_FACTOR

        Returns:
            Dict[etf_code, {target, min, max, deviation}]
        """
        if k_factor is None:
            k_factor = cls.K_FACTOR

        result = {}

        for asset in cls.STRATEGIC_ASSETS:
            target = asset.target_weight
            vol = asset.volatility

            # 计算偏离度: K × 目标权重 × 年化波动率
            deviation = k_factor * target * vol

            # 国债/现金固定±3%，不参与动态计算
            if asset.asset_category == ETFCategory.BOND_CASH:
                deviation = Decimal('0.03')

            # 向上取整到1%
            deviation_rounded = Decimal(str(deviation)).quantize(Decimal('0.01'))

            # 计算容忍区间
            min_weight = target - deviation_rounded
            max_weight = target + deviation_rounded

            # 确保区间有效
            min_weight = max(Decimal('0'), min_weight)
            max_weight = min(Decimal('1'), max_weight)

            result[asset.etf_code] = {
                'target': target,
                'min': min_weight,
                'max': max_weight,
                'deviation': deviation_rounded,
                'volatility': vol,
                'k_factor': k_factor
            }

        return result

    @classmethod
    def get_rebalancing_dates(cls) -> Dict[str, str]:
        """获取再平衡执行日期"""
        return {
            'annual': '12-30',  # 年度再平衡: 12月30日
            'q1': '12-30',      # 第一季度: 12月30日(与年度合并)
            'q2': '04-01',      # 第二季度: 4月1日
            'q3': '07-01',      # 第三季度: 7月1日
            'q4': '10-01',      # 第四季度: 10月1日
        }

    @classmethod
    def get_investment_amount(cls) -> Dict[str, Decimal]:
        """获取定投金额配置"""
        return {
            'quarterly_base': Decimal('7500'),      # 季度基础定投
            'quarterly_increased': Decimal('11250'),  # 上浮后定投 (×1.5)
            'annual_total': Decimal('30000'),      # 年度总定投
        }

    @classmethod
    def get_equity_etf_codes(cls) -> List[str]:
        """获取权益类ETF代码列表"""
        return cls.EQUITY_ETF_CODES.copy()

    @classmethod
    def is_equity_etf(cls, etf_code: str) -> bool:
        """判断是否为权益类ETF"""
        return etf_code in cls.EQUITY_ETF_CODES


# 便捷函数
def get_strategic_config() -> StrategicConfig:
    """获取战略配置实例"""
    return StrategicConfig


def get_strategic_assets_for_rebalancing() -> List[Dict[str, Any]]:
    """获取用于再平衡计算的资产配置字典"""
    assets = StrategicConfig.get_strategic_assets()
    return [
        {
            'etf_code': a.etf_code,
            'etf_name': a.etf_name,
            'target_weight': a.target_weight,
            'weight_min': a.weight_min,
            'weight_max': a.weight_max,
        }
        for a in assets
    ]

# app/signal_engine/core.py
from decimal import Decimal
from typing import List, Dict, Any, Optional
import logging
from datetime import datetime
from enum import Enum
import json

logger = logging.getLogger(__name__)

class SignalLevel(Enum):
    """信号等级 - 设计说明书2.2.1节"""
    L1 = "L1"  # 紧急动用本金信号
    L2 = "L2"  # 极端情况安全阀信号  
    L3 = "L3"  # 阈值再平衡信号
    L4 = "L4"  # 定时再平衡信号
    L5 = "L5"  # 回撤预警信号

class SystemState(Enum):
    """系统状态 - 设计说明书2.2.1节"""
    NORMAL = "NORMAL"
    PENDING = "PENDING" 
    EXECUTING = "EXECUTING"
    EMERGENCY = "EMERGENCY"

class TriggerSource(Enum):
    """触发来源 - 设计说明书2.1.1节"""
    REBALANCE_THRESHOLD = "REBALANCE_THRESHOLD"      # 阈值再平衡
    REBALANCE_SCHEDULED = "REBALANCE_SCHEDULED"      # 定时再平衡  
    SAFETY_VALVE = "SAFETY_VALVE"                    # 安全阀
    L1_WITHDRAWAL = "L1_WITHDRAWAL"                  # L1动用本金

class SignalDecisionEngine:
    """信号决策引擎 - 设计说明书2.2节（核心中的核心）"""
    
    def __init__(self):
        from app.rebalancing.calculator import RebalancingCalculator
        self.calculator = RebalancingCalculator()
    
    def evaluate_and_generate_signal(self, portfolio_id: int = 1) -> Optional[Dict[str, Any]]:
        """
        评估并生成信号 - 设计说明书2.2.2节伪代码实现
        
        返回:
            信号信息 {signal_level, trigger_source, orders, ...}
        """
        try:
            logger.info("开始信号评估...")
            
            # 1. 获取当前系统状态
            current_state = self._get_system_state()
            logger.info(f"当前系统状态: {current_state}")
            
            # 2. 收集原始信号
            raw_signals = self._collect_raw_signals(portfolio_id)
            if not raw_signals:
                logger.info("无触发信号")
                return None
            
            # 3. 确定最高优先级信号
            highest_signal = self._determine_highest_priority(raw_signals)
            logger.info(f"最高优先级信号: {highest_signal['level']} - {highest_signal['source']}")
            
            # 4. 根据状态和信号等级进行裁决
            signal_result = self._arbitrate_signal(current_state, highest_signal, portfolio_id)
            
            if signal_result:
                # 5. 保存信号到数据库
                signal_id = self._save_operation_signal(signal_result)
                signal_result['signal_id'] = signal_id
                logger.info(f"信号生成完成，信号ID: {signal_id}")
            
            return signal_result
            
        except Exception as e:
            logger.error(f"信号评估失败: {e}")
            return None
    
    def _collect_raw_signals(self, portfolio_id: int) -> List[Dict[str, Any]]:
        """收集原始信号"""
        raw_signals = []
        
        # L3信号：阈值再平衡检查
        l3_signal = self._check_rebalancing_threshold(portfolio_id)
        if l3_signal:
            raw_signals.append(l3_signal)
        
        # L4信号：定时再平衡检查
        l4_signal = self._check_scheduled_rebalancing(portfolio_id)
        if l4_signal:
            raw_signals.append(l4_signal)
        
        # L2信号：安全阀检查（简化实现）
        l2_signal = self._check_risk_management(portfolio_id)
        if l2_signal:
            raw_signals.append(l2_signal)
        
        logger.info(f"收集到 {len(raw_signals)} 个原始信号")
        return raw_signals
    
    def _check_rebalancing_threshold(self, portfolio_id: int) -> Optional[Dict[str, Any]]:
        """检查阈值再平衡 - L3信号"""
        try:
            portfolio_data = self._get_portfolio_data(portfolio_id)
            if not portfolio_data:
                return None
            
            has_threshold_breach = self.calculator.check_weight_thresholds(
                portfolio_data['holdings'],
                portfolio_data['cash_balance'],
                portfolio_data['strategic_assets']
            )
            
            if has_threshold_breach:
                orders = self.calculator.calculate_rebalancing_orders(
                    portfolio_data['holdings'],
                    portfolio_data['cash_balance'],
                    portfolio_data['strategic_assets'],
                    rebalance_type='THRESHOLD'
                )
                
                if orders:
                    return {
                        'level': SignalLevel.L3,
                        'source': TriggerSource.REBALANCE_THRESHOLD,
                        'orders': orders,
                        'trigger_data': {
                            'total_assets': float(portfolio_data['total_assets']),
                            'breach_count': len([h for h in portfolio_data['holdings'] 
                                               if self._is_weight_breached(h, portfolio_data)]),
                            'check_time': datetime.now().isoformat()
                        }
                    }
            
            return None
            
        except Exception as e:
            logger.error(f"阈值再平衡检查失败: {e}")
            return None
    
    def _check_scheduled_rebalancing(self, portfolio_id: int) -> Optional[Dict[str, Any]]:
        """检查定时再平衡 - L4信号"""
        today = datetime.now()
        
        # 年度再平衡检查（12月30日）
        if today.month == 12 and today.day == 30:
            return self._generate_annual_rebalance_signal(portfolio_id)
        
        # 季度定投再平衡检查（3,6,9,12月的第一个交易日）
        elif today.month in [3, 6, 9, 12] and today.day <= 5:
            return self._generate_quarterly_rebalance_signal(portfolio_id)
        
        return None
    
    def _generate_annual_rebalance_signal(self, portfolio_id: int) -> Optional[Dict[str, Any]]:
        """生成年度再平衡信号"""
        try:
            portfolio_data = self._get_portfolio_data(portfolio_id)
            if not portfolio_data:
                return None
            
            orders = self.calculator.calculate_rebalancing_orders(
                portfolio_data['holdings'],
                portfolio_data['cash_balance'],
                portfolio_data['strategic_assets'],
                rebalance_type='ANNUAL'
            )
            
            if orders:
                return {
                    'level': SignalLevel.L4,
                    'source': TriggerSource.REBALANCE_SCHEDULED,
                    'orders': orders,
                    'trigger_data': {
                        'rebalance_type': 'ANNUAL',
                        'total_assets': float(portfolio_data['total_assets']),
                        'check_time': datetime.now().isoformat()
                    }
                }
            
            return None
            
        except Exception as e:
            logger.error(f"生成年度再平衡信号失败: {e}")
            return None
    
    def _generate_quarterly_rebalance_signal(self, portfolio_id: int) -> Optional[Dict[str, Any]]:
        """生成季度再平衡信号"""
        try:
            portfolio_data = self._get_portfolio_data(portfolio_id)
            if not portfolio_data:
                return None
            
            # 获取定投资金和累计股息
            new_investment = Decimal('7500')  # 季度定投金额
            dividend_accumulated = self._get_accumulated_dividends(portfolio_id)
            total_new_investment = new_investment + dividend_accumulated
            
            orders = self.calculator.calculate_rebalancing_orders(
                portfolio_data['holdings'],
                portfolio_data['cash_balance'],
                portfolio_data['strategic_assets'],
                new_investment=total_new_investment,
                rebalance_type='QUARTERLY'
            )
            
            if orders:
                return {
                    'level': SignalLevel.L4,
                    'source': TriggerSource.REBALANCE_SCHEDULED,
                    'orders': orders,
                    'trigger_data': {
                        'rebalance_type': 'QUARTERLY',
                        'new_investment': float(total_new_investment),
                        'dividend_accumulated': float(dividend_accumulated),
                        'total_assets': float(portfolio_data['total_assets']),
                        'check_time': datetime.now().isoformat()
                    }
                }
            
            return None
            
        except Exception as e:
            logger.error(f"生成季度再平衡信号失败: {e}")
            return None
    
    def _check_risk_management(self, portfolio_id: int) -> Optional[Dict[str, Any]]:
        """检查风险安全阀 - L2信号（简化实现）"""
        # 这里实现安全阀逻辑（泡沫止盈阀、流动性减仓阀等）
        # 暂时返回None，后续实现
        return None
    
    def _determine_highest_priority(self, signals: List[Dict[str, Any]]) -> Dict[str, Any]:
        """确定最高优先级信号"""
        if not signals:
            return None
        
        # 按信号等级排序：L1 > L2 > L3 > L4 > L5
        priority_order = [SignalLevel.L1, SignalLevel.L2, SignalLevel.L3, SignalLevel.L4, SignalLevel.L5]
        
        for level in priority_order:
            for signal in signals:
                if signal['level'] == level:
                    return signal
        
        return signals[0]  # 默认返回第一个
    
    def _arbitrate_signal(self, current_state: SystemState, signal: Dict[str, Any], portfolio_id: int) -> Optional[Dict[str, Any]]:
        """信号裁决 - 设计说明书2.2.2节状态机逻辑"""
        signal_level = signal['level']
        
        if current_state in [SystemState.NORMAL, SystemState.PENDING]:
            if signal_level in [SignalLevel.L1, SignalLevel.L2]:
                # 硬中断逻辑
                if current_state == SystemState.PENDING:
                    self._invalidate_previous_signal()
                
                return self._generate_new_signal(signal, portfolio_id)
            
            elif signal_level in [SignalLevel.L3, SignalLevel.L4]:
                # 常规生成信号
                if current_state == SystemState.NORMAL:
                    return self._generate_new_signal(signal, portfolio_id)
                # PENDING状态下忽略同级或低级信号
        
        elif current_state == SystemState.EXECUTING:
            if signal_level in [SignalLevel.L1, SignalLevel.L2]:
                # 硬中断：生成新信号，指令撤销前序订单
                return self._generate_interrupt_signal(signal, portfolio_id)
            # 其他信号在EXECUTING状态下被忽略
        
        logger.info(f"信号被忽略: 状态={current_state}, 信号={signal_level}")
        return None
    
    def _generate_new_signal(self, signal: Dict[str, Any], portfolio_id: int) -> Dict[str, Any]:
        """生成新信号"""
        return {
            'signal_level': signal['level'].value,
            'trigger_source': signal['source'].value,
            'orders': signal['orders'],
            'trigger_data': signal['trigger_data'],
            'portfolio_id': portfolio_id,
            'generated_at': datetime.now().isoformat(),
            'requires_hard_interrupt': signal['level'] in [SignalLevel.L1, SignalLevel.L2]
        }
    
    def _generate_interrupt_signal(self, signal: Dict[str, Any], portfolio_id: int) -> Dict[str, Any]:
        """生成中断信号"""
        result = self._generate_new_signal(signal, portfolio_id)
        result['interrupt_action'] = {
            'cancel_previous_orders': True,
            'accept_executed_orders': True,
            'message': '立即撤销前序未成交订单，接受已成交部分'
        }
        return result
    
    def _save_operation_signal(self, signal_result: Dict[str, Any]) -> int:
        """保存操作信号到数据库"""
        try:
            from services.database import get_db_connection
            
            conn = get_db_connection()
            if not conn:
                logger.error("无法获取数据库连接")
                return 0
                
            cursor = conn.cursor()
            
            # 插入操作信号
            cursor.execute("""
                INSERT INTO operation_signals 
                (trigger_source, signal_level, trigger_data, portfolio_id, status)
                VALUES (%s, %s, %s, %s, 'GENERATED')
            """, (
                signal_result['trigger_source'],
                signal_result['signal_level'], 
                json.dumps(signal_result['trigger_data']),
                signal_result['portfolio_id']
            ))
            
            signal_id = cursor.lastrowid
            
            # 插入操作订单
            for order in signal_result['orders']:
                cursor.execute("""
                    INSERT INTO operation_orders 
                    (operation_signal_id, etf_code, action, amount, reference_price, limit_price, order_status)
                    VALUES (%s, %s, %s, %s, %s, %s, 'PENDING')
                """, (
                    signal_id, 
                    order['etf_code'],
                    order['action'],
                    order['amount'],
                    order['reference_price'],
                    order['limit_price']
                ))
            
            conn.commit()
            cursor.close()
            conn.close()
            
            logger.info(f"操作信号保存成功，信号ID: {signal_id}, 订单数: {len(signal_result['orders'])}")
            return signal_id
            
        except Exception as e:
            logger.error(f"保存操作信号失败: {e}")
            return 0
    
    # === 辅助方法 ===
    def _get_system_state(self) -> SystemState:
        """获取系统状态"""
        try:
            from services.database import get_db_connection
            
            conn = get_db_connection()
            if not conn:
                return SystemState.NORMAL
                
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT current_state FROM system_state WHERE id = 1")
            result = cursor.fetchone()
            
            cursor.close()
            conn.close()
            
            if result:
                return SystemState(result['current_state'])
            else:
                return SystemState.NORMAL
                
        except Exception as e:
            logger.error(f"获取系统状态失败: {e}")
            return SystemState.NORMAL
    
    def _get_portfolio_data(self, portfolio_id: int) -> Optional[Dict[str, Any]]:
        """获取组合数据"""
        try:
            from services.database import get_db_connection
            
            conn = get_db_connection()
            if not conn:
                return None
                
            cursor = conn.cursor(dictionary=True)
            
            # 获取当前持仓
            cursor.execute("""
                SELECT 
                    se.etf_code,
                    ph.current_shares as quantity,
                    se.current_price,
                    (ph.current_shares * se.current_price) as current_value
                FROM portfolio_holdings ph
                JOIN strategic_etfs se ON ph.etf_id = se.id
                WHERE ph.portfolio_id = %s
            """, (portfolio_id,))
            
            holdings = []
            for row in cursor.fetchall():
                holdings.append({
                    'etf_code': row['etf_code'],
                    'quantity': row['quantity'],
                    'current_price': Decimal(str(row['current_price'])),
                    'current_value': Decimal(str(row['current_value']))
                })
            
            # 获取现金余额
            cursor.execute("""
                SELECT available_balance 
                FROM cash_accounts 
                WHERE portfolio_id = %s AND status = 'ACTIVE'
            """, (portfolio_id,))
            
            cash_result = cursor.fetchone()
            cash_balance = Decimal(str(cash_result['available_balance'])) if cash_result else Decimal('0')
            
            # 获取战略配置
            cursor.execute("""
                SELECT etf_code, target_weight, tolerance_lower as weight_min, tolerance_upper as weight_max
                FROM strategic_etfs 
                WHERE is_active = 1
                ORDER BY target_weight DESC
            """)
            
            strategic_assets = []
            for row in cursor.fetchall():
                strategic_assets.append({
                    'etf_code': row['etf_code'],
                    'target_weight': Decimal(str(row['target_weight'])),
                    'weight_min': Decimal(str(row['weight_min'])),
                    'weight_max': Decimal(str(row['weight_max']))
                })
            
            cursor.close()
            conn.close()
            
            total_assets = sum(h['current_value'] for h in holdings) + cash_balance
            
            return {
                'holdings': holdings,
                'cash_balance': cash_balance,
                'strategic_assets': strategic_assets,
                'total_assets': total_assets
            }
            
        except Exception as e:
            logger.error(f"获取组合数据失败: {e}")
            # 返回模拟数据用于测试
            return self._get_mock_portfolio_data()
    
    def _get_mock_portfolio_data(self) -> Dict[str, Any]:
        """获取模拟组合数据（用于测试）"""
        return {
            'holdings': [
                {
                    'etf_code': '510330.XSHG',
                    'current_value': Decimal('90000'),
                    'current_price': Decimal('4.832')
                },
                {
                    'etf_code': '159915.XSHE', 
                    'current_value': Decimal('60000'),
                    'current_price': Decimal('3.176')
                }
            ],
            'cash_balance': Decimal('105000'),
            'strategic_assets': [
                {
                    'etf_code': '510330.XSHG',
                    'target_weight': Decimal('0.30'),
                    'weight_min': Decimal('0.25'),
                    'weight_max': Decimal('0.35')
                },
                {
                    'etf_code': '159915.XSHE',
                    'target_weight': Decimal('0.20'),
                    'weight_min': Decimal('0.14'), 
                    'weight_max': Decimal('0.26')
                }
            ],
            'total_assets': Decimal('255000')
        }
    
    def _get_accumulated_dividends(self, portfolio_id: int) -> Decimal:
        """获取累计股息"""
        try:
            from services.database import get_db_connection
            
            conn = get_db_connection()
            if not conn:
                return Decimal('0')
                
            cursor = conn.cursor()
            cursor.execute("""
                SELECT COALESCE(SUM(total_dividend), 0) as total_dividends
                FROM dividend_records 
                WHERE portfolio_id = %s AND reinvested = 0
            """, (portfolio_id,))
            
            result = cursor.fetchone()
            cursor.close()
            conn.close()
            
            return Decimal(str(result[0])) if result else Decimal('0')
            
        except Exception as e:
            logger.error(f"获取累计股息失败: {e}")
            return Decimal('300')  # 模拟数据
    
    def _invalidate_previous_signal(self):
        """作废前序信号"""
        try:
            from services.database import get_db_connection
            
            conn = get_db_connection()
            if not conn:
                return
                
            cursor = conn.cursor()
            cursor.execute("""
                UPDATE operation_signals 
                SET status = 'INTERRUPTED' 
                WHERE status IN ('GENERATED', 'PENDING')
            """)
            
            conn.commit()
            cursor.close()
            conn.close()
            
            logger.info("前序信号已作废")
            
        except Exception as e:
            logger.error(f"作废前序信号失败: {e}")
    
    def _is_weight_breached(self, holding: Dict[str, Any], portfolio_data: Dict[str, Any]) -> bool:
        """检查权重是否突破容忍区间"""
        total_assets = portfolio_data['total_assets']
        current_weight = holding['current_value'] / total_assets
        
        strategic_assets_map = {a['etf_code']: a for a in portfolio_data['strategic_assets']}
        config = strategic_assets_map.get(holding['etf_code'])
        
        if config:
            return current_weight < config['weight_min'] or current_weight > config['weight_max']
        
        return False
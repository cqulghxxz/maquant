import logging
from datetime import datetime

logger = logging.getLogger(__name__)

class TradeExecutionService:
    """交易执行服务 - 补充执行功能"""
    
    def validate_order_execution(self, order_id, execution_data):
        """验证订单执行"""
        try:
            # 验证执行数据格式
            required_fields = ['etf_code', 'action', 'executed_price', 'executed_quantity']
            for trade in execution_data:
                for field in required_fields:
                    if field not in trade:
                        raise ValueError(f"缺少必要字段: {field}")
            
            logger.info(f"订单执行验证通过: {order_id}")
            return True
            
        except Exception as e:
            logger.error(f"订单执行验证失败: {e}")
            raise
    
    def calculate_slippage(self, planned_price, executed_price):
        """计算滑点"""
        slippage = (executed_price - planned_price) / planned_price * 100
        return round(slippage, 4)  # 保留4位小数
    
    def generate_execution_report(self, order_id, execution_data):
        """生成执行报告"""
        total_executed_amount = 0
        total_slippage = 0
        trade_count = len(execution_data)
        
        for trade in execution_data:
            planned_amount = trade.get('planned_amount', 0)
            executed_amount = trade.get('executed_amount', 0)
            slippage = trade.get('slippage', 0)
            
            total_executed_amount += executed_amount
            total_slippage += slippage
        
        avg_slippage = total_slippage / trade_count if trade_count > 0 else 0
        
        return {
            'order_id': order_id,
            'execution_time': datetime.now().isoformat(),
            'trade_count': trade_count,
            'total_executed_amount': total_executed_amount,
            'average_slippage': round(avg_slippage, 4),
            'trades': execution_data
        }
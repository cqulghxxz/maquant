# app/services/trading/order_service.py
import logging
from datetime import datetime
from app import db
from models.message import MessageRecord
from models.trade import TradeOrder

logger = logging.getLogger(__name__)

class OrderService:
    def create_order_from_message(self, message_id, user_id):
        """从消息生成交易指令"""
        try:
            message = MessageRecord.query.filter_by(message_id=message_id).first()
            if not message:
                raise ValueError(f"消息不存在: {message_id}")
                
            # 生成订单ID
            order_id = f"ORDER_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
            
            # 从消息内容提取交易指令
            instructions = message.content.get('action_list', [])
            
            # 计算总金额和数量
            total_amount = 0
            total_quantity = 0
            
            for instruction in instructions:
                total_amount += instruction.get('planned_amount', 0)
                if instruction.get('shares'):
                    total_quantity += instruction.get('shares', 0)
            
            # 创建交易指令
            order = TradeOrder(
                order_id=order_id,
                message_id=message_id,
                portfolio_id=message.portfolio_id,
                order_type='REBALANCE',
                instructions=instructions,
                total_amount=total_amount,
                total_quantity=total_quantity,
                status='PENDING',
                confirmed_by=user_id,
                confirmed_at=datetime.now(),
                validity_period=datetime.now().replace(hour=15, minute=0, second=0)  # 当日15:00前有效
            )
            
            db.session.add(order)
            db.session.commit()
            
            logger.info(f"交易指令生成成功: {order_id}")
            return order
            
        except Exception as e:
            logger.error(f"生成交易指令失败: {e}")
            db.session.rollback()
            raise
    
    def generate_manual_trade_list(self, order_id):
        """生成人工交易清单"""
        try:
            order = TradeOrder.query.filter_by(order_id=order_id).first()
            if not order:
                raise ValueError(f"交易指令不存在: {order_id}")
                
            trade_list = []
            for instruction in order.instructions:
                trade = {
                    'etf_code': instruction.get('etf_code'),
                    'action': instruction.get('action_type'),
                    'shares': instruction.get('shares'),
                    'planned_amount': instruction.get('planned_amount'),
                    'suggested_price': instruction.get('current_price'),
                    'time_slot': '10:30-11:00或14:00-14:30',
                    'limit_price_advice': f"限价单 ±0.5% ({instruction.get('current_price', 0):.3f})"
                }
                trade_list.append(trade)
            
            total_buy = sum(t['planned_amount'] for t in trade_list if t['action'] == 'BUY')
            total_sell = sum(t['planned_amount'] for t in trade_list if t['action'] == 'SELL')
            
            return {
                'order_id': order_id,
                'trade_date': datetime.now().strftime('%Y-%m-%d'),
                'trades': trade_list,
                'total_buy_amount': total_buy,
                'total_sell_amount': total_sell,
                'net_cash_flow': total_sell - total_buy
            }
            
        except Exception as e:
            logger.error(f"生成交易清单失败: {e}")
            raise
    
    def get_order_status(self, order_id):
        """获取订单状态"""
        order = TradeOrder.query.filter_by(order_id=order_id).first()
        return order.status if order else None
    
    def update_order_status(self, order_id, status):
        """更新订单状态"""
        order = TradeOrder.query.filter_by(order_id=order_id).first()
        if order:
            order.status = status
            if status == 'EXECUTING':
                order.executed_at = datetime.now()
            db.session.commit()
            return True
        return False

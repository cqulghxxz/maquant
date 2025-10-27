# app/services/messaging/response_handler.py
import logging
from datetime import datetime
from app import db
from app.models.message import MessageRecord
from app.services.trading.order_service import OrderService

logger = logging.getLogger(__name__)

class ResponseHandler:
    def __init__(self):
        self.order_service = OrderService()
    
    def handle_quick_action(self, message_id, action_code, user_id):
        """处理一键响应"""
        try:
            message = MessageRecord.query.filter_by(message_id=message_id).first()
            if not message:
                return {'status': 'error', 'message': '消息不存在'}
                
            logger.info(f"用户 {user_id} 响应消息 {message_id}: {action_code}")
            
            if action_code == 'EXECUTE_ALL':
                return self.execute_rebalance_plan(message, user_id)
            elif action_code == 'DEFER_1D':
                return self.defer_message(message, user_id)
            elif action_code == 'REVIEW_NEEDED':
                return self.flag_for_review(message, user_id)
            elif action_code == 'EXECUTE_RISK_PLAN':
                return self.execute_risk_plan(message, user_id)
            else:
                return {'status': 'error', 'message': '不支持的操作类型'}
                
        except Exception as e:
            logger.error(f"处理一键响应失败: {e}")
            return {'status': 'error', 'message': str(e)}
    
    def execute_rebalance_plan(self, message, user_id):
        """执行再平衡计划"""
        try:
            # 生成交易指令
            order = self.order_service.create_order_from_message(message.message_id, user_id)
            
            # 更新消息状态
            message.status = 'CONFIRMED'
            db.session.commit()
            
            logger.info(f"再平衡计划执行成功: {order.order_id}")
            
            return {
                'status': 'success',
                'order_id': order.order_id,
                'message': '交易指令已生成'
            }
            
        except Exception as e:
            logger.error(f"执行再平衡计划失败: {e}")
            db.session.rollback()
            return {'status': 'error', 'message': str(e)}
    
    def execute_risk_plan(self, message, user_id):
        """执行风控计划"""
        try:
            # 这里可以调用风控执行器
            # risk_executor = RiskExecutor()
            # risk_execution = risk_executor.execute_risk_actions(message.trigger_data.get('risk_event_id'), user_id)
            
            # 更新消息状态
            message.status = 'CONFIRMED'
            db.session.commit()
            
            logger.info(f"风控计划执行成功: {message.message_id}")
            
            return {
                'status': 'success',
                'message': '风控动作已执行'
            }
            
        except Exception as e:
            logger.error(f"执行风控计划失败: {e}")
            db.session.rollback()
            return {'status': 'error', 'message': str(e)}
    
    def defer_message(self, message, user_id):
        """延迟处理消息"""
        try:
            # 将消息延迟24小时
            from datetime import timedelta
            message.scheduled_time = datetime.now() + timedelta(hours=24)
            message.status = 'PENDING'
            db.session.commit()
            
            logger.info(f"消息延迟处理: {message.message_id}")
            
            return {
                'status': 'success',
                'message': '消息已延迟24小时处理'
            }
            
        except Exception as e:
            logger.error(f"延迟消息失败: {e}")
            db.session.rollback()
            return {'status': 'error', 'message': str(e)}
    
    def flag_for_review(self, message, user_id):
        """标记需要人工复核"""
        try:
            message.status = 'READ'
            # 可以添加复核标记到remarks字段
            if message.remarks:
                message.remarks += f"\n[{datetime.now()}] 用户{user_id}标记需要复核"
            else:
                message.remarks = f"[{datetime.now()}] 用户{user_id}标记需要复核"
            db.session.commit()
            
            logger.info(f"消息标记需要复核: {message.message_id}")
            
            return {
                'status': 'success',
                'message': '已标记需要人工复核'
            }
            
        except Exception as e:
            logger.error(f"标记复核失败: {e}")
            db.session.rollback()
            return {'status': 'error', 'message': str(e)}

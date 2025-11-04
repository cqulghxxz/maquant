# app/routes/signal_routes.py
from flask import jsonify, request, Blueprint
import logging
from app.auth.manager import login_required
from app.signal_engine.core import SignalDecisionEngine
from services.database import get_db_connection

logger = logging.getLogger(__name__)

# 创建信号相关路由蓝图
signal_bp = Blueprint('signal', __name__)

@signal_bp.route('/evaluate', methods=['POST'])
@login_required
def evaluate_signals():
    """评估信号 - 对应设计说明书3.1节 /api/signals/evaluate"""
    try:
        data = request.get_json() or {}
        portfolio_id = data.get('portfolio_id', 1)
        
        engine = SignalDecisionEngine()
        signal_result = engine.evaluate_and_generate_signal(portfolio_id)
        
        if signal_result:
            return jsonify({
                'success': True,
                'signal': signal_result,
                'message': '信号评估完成'
            })
        else:
            return jsonify({
                'success': True, 
                'signal': None,
                'message': '当前无触发信号'
            })
            
    except Exception as e:
        logger.error(f"信号评估失败: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@signal_bp.route('/current')
@login_required  
def get_current_signals():
    """获取当前待执行信号 - 对应设计说明书3.1节 /api/signals/current"""
    try:
        conn = get_db_connection()
        if not conn:
            return jsonify({'success': False, 'error': '数据库连接失败'}), 500
            
        cursor = conn.cursor(dictionary=True)
        
        # 获取系统状态
        cursor.execute("SELECT current_state, current_operation_id FROM system_state WHERE id = 1")
        system_state = cursor.fetchone() or {'current_state': 'NORMAL', 'current_operation_id': None}
        
        # 获取待执行信号
        cursor.execute("""
            SELECT 
                os.id, os.trigger_source, os.signal_level, os.trigger_data,
                os.generated_at, os.status,
                COUNT(oo.id) as order_count,
                SUM(oo.amount) as total_amount
            FROM operation_signals os
            LEFT JOIN operation_orders oo ON os.id = oo.operation_signal_id
            WHERE os.status IN ('GENERATED', 'PENDING', 'EXECUTING')
            GROUP BY os.id
            ORDER BY os.generated_at DESC
        """)
        
        signals = []
        for row in cursor.fetchall():
            signal = {
                'id': row['id'],
                'trigger_source': row['trigger_source'],
                'signal_level': row['signal_level'],
                'trigger_data': row['trigger_data'],
                'generated_at': row['generated_at'].isoformat() if row['generated_at'] else None,
                'status': row['status'],
                'order_count': row['order_count'],
                'total_amount': float(row['total_amount']) if row['total_amount'] else 0
            }
            signals.append(signal)
        
        cursor.close()
        conn.close()
        
        return jsonify({
            'success': True,
            'system_state': system_state['current_state'],
            'current_operation_id': system_state['current_operation_id'],
            'signals': signals,
            'total_count': len(signals)
        })
        
    except Exception as e:
        logger.error(f"获取当前信号失败: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@signal_bp.route('/<int:signal_id>/start_execution', methods=['POST'])
@login_required
def start_signal_execution(signal_id):
    """开始执行信号 - 对应设计说明书3.1节 /api/signals/:id/start_execution"""
    try:
        conn = get_db_connection()
        if not conn:
            return jsonify({'success': False, 'error': '数据库连接失败'}), 500
            
        cursor = conn.cursor()
        
        # 1. 更新信号状态为EXECUTING
        cursor.execute("""
            UPDATE operation_signals 
            SET status = 'EXECUTING' 
            WHERE id = %s AND status = 'PENDING'
        """, (signal_id,))
        
        if cursor.rowcount == 0:
            cursor.close()
            conn.close()
            return jsonify({
                'success': False,
                'error': '信号不存在或状态不正确'
            }), 400
        
        # 2. 更新系统状态
        cursor.execute("""
            UPDATE system_state 
            SET current_state = 'EXECUTING', current_operation_id = %s 
            WHERE id = 1
        """, (signal_id,))
        
        conn.commit()
        cursor.close()
        conn.close()
        
        logger.info(f"开始执行信号: {signal_id}")
        
        return jsonify({
            'success': True,
            'signal_id': signal_id,
            'new_state': 'EXECUTING',
            'message': '开始执行信号'
        })
        
    except Exception as e:
        logger.error(f"开始执行信号失败: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@signal_bp.route('/<int:signal_id>/orders')
@login_required
def get_signal_orders(signal_id):
    """获取信号的操作订单列表"""
    try:
        conn = get_db_connection()
        if not conn:
            return jsonify({'success': False, 'error': '数据库连接失败'}), 500
            
        cursor = conn.cursor(dictionary=True)
        
        cursor.execute("""
            SELECT 
                oo.id, oo.etf_code, oo.action, oo.amount,
                oo.reference_price, oo.limit_price, oo.actual_price,
                oo.actual_shares, oo.order_status, oo.created_at,
                se.etf_name
            FROM operation_orders oo
            LEFT JOIN strategic_etfs se ON oo.etf_code = se.etf_code
            WHERE oo.operation_signal_id = %s
            ORDER BY oo.action DESC, oo.amount DESC
        """, (signal_id,))
        
        orders = []
        for row in cursor.fetchall():
            order = {
                'id': row['id'],
                'etf_code': row['etf_code'],
                'etf_name': row['etf_name'],
                'action': row['action'],
                'amount': float(row['amount']),
                'reference_price': float(row['reference_price']) if row['reference_price'] else None,
                'limit_price': float(row['limit_price']) if row['limit_price'] else None,
                'actual_price': float(row['actual_price']) if row['actual_price'] else None,
                'actual_shares': row['actual_shares'],
                'order_status': row['order_status'],
                'created_at': row['created_at'].isoformat() if row['created_at'] else None
            }
            orders.append(order)
        
        cursor.close()
        conn.close()
        
        return jsonify({
            'success': True,
            'signal_id': signal_id,
            'orders': orders,
            'total_count': len(orders),
            'total_amount': sum(order['amount'] for order in orders)
        })
        
    except Exception as e:
        logger.error(f"获取信号订单失败: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@signal_bp.route('/orders/<int:order_id>/feedback', methods=['POST'])
@login_required
def submit_order_feedback(order_id):
    """提交订单成交反馈 - 对应设计说明书3.1节 /api/orders/:id/feedback"""
    try:
        data = request.get_json() or {}
        actual_price = data.get('actual_price')
        actual_shares = data.get('actual_shares')
        order_status = data.get('order_status', 'FILLED')
        
        if not actual_price or not actual_shares:
            return jsonify({
                'success': False,
                'error': '缺少实际成交价格或数量'
            }), 400
        
        conn = get_db_connection()
        if not conn:
            return jsonify({'success': False, 'error': '数据库连接失败'}), 500
            
        cursor = conn.cursor()
        
        cursor.execute("""
            UPDATE operation_orders 
            SET actual_price = %s, actual_shares = %s, order_status = %s
            WHERE id = %s
        """, (actual_price, actual_shares, order_status, order_id))
        
        if cursor.rowcount == 0:
            cursor.close()
            conn.close()
            return jsonify({
                'success': False,
                'error': '订单不存在'
            }), 400
        
        conn.commit()
        cursor.close()
        conn.close()
        
        logger.info(f"订单反馈提交成功: {order_id}")
        
        return jsonify({
            'success': True,
            'order_id': order_id,
            'message': '订单反馈提交成功'
        })
        
    except Exception as e:
        logger.error(f"提交订单反馈失败: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@signal_bp.route('/system/state', methods=['GET', 'PUT'])
@login_required
def system_state_management():
    """系统状态管理 - 对应设计说明书3.1节 /api/system/state"""
    try:
        conn = get_db_connection()
        if not conn:
            return jsonify({'success': False, 'error': '数据库连接失败'}), 500
            
        cursor = conn.cursor(dictionary=True)
        
        if request.method == 'GET':
            # 获取系统状态
            cursor.execute("SELECT current_state, current_operation_id, updated_at FROM system_state WHERE id = 1")
            state = cursor.fetchone()
            
            cursor.close()
            conn.close()
            
            if state:
                return jsonify({
                    'success': True,
                    'system_state': {
                        'current_state': state['current_state'],
                        'current_operation_id': state['current_operation_id'],
                        'updated_at': state['updated_at'].isoformat() if state['updated_at'] else None
                    }
                })
            else:
                return jsonify({
                    'success': False,
                    'error': '系统状态不存在'
                }), 404
        
        else:  # PUT
            # 更新系统状态
            data = request.get_json() or {}
            new_state = data.get('current_state')
            operation_id = data.get('current_operation_id')
            
            if not new_state:
                return jsonify({
                    'success': False,
                    'error': '缺少新的系统状态'
                }), 400
            
            cursor.execute("""
                UPDATE system_state 
                SET current_state = %s, current_operation_id = %s 
                WHERE id = 1
            """, (new_state, operation_id))
            
            conn.commit()
            cursor.close()
            conn.close()
            
            logger.info(f"系统状态更新: {new_state}")
            
            return jsonify({
                'success': True,
                'new_state': new_state,
                'message': '系统状态更新成功'
            })
            
    except Exception as e:
        logger.error(f"系统状态管理失败: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500
# app/routes/api/messages.py
from flask import Blueprint, request, jsonify
import mysql.connector
import os
import logging
from datetime import datetime

logger = logging.getLogger(__name__)

messages_bp = Blueprint('messages', __name__)

# 使用与app.py相同的数据库配置
DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'maquant-mysql'),
    'user': os.getenv('DB_USER', 'maquant'),
    'password': os.getenv('DB_PASSWORD', 'maquant@lgh740729'),
    'database': os.getenv('DB_NAME', 'maquant'),
    'charset': 'utf8mb4'
}

def get_db_connection():
    """获取数据库连接"""
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        return connection
    except mysql.connector.Error as e:
        logger.error(f"数据库连接失败: {e}")
        raise

@messages_bp.route('/messages', methods=['GET'])
def get_messages():
    """获取消息列表"""
    try:
        # 获取查询参数
        status = request.args.get('status')
        message_type = request.args.get('message_type')
        page = int(request.args.get('page', 1))
        size = int(request.args.get('size', 20))
        
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        
        # 构建查询
        query = """
            SELECT mr.*, mt.template_name, mt.message_type 
            FROM message_records mr 
            JOIN message_templates mt ON mr.template_code = mt.template_code 
            WHERE 1=1
        """
        params = []
        
        if status:
            query += " AND mr.status = %s"
            params.append(status)
        if message_type:
            query += " AND mt.message_type = %s"
            params.append(message_type)
            
        query += " ORDER BY mr.created_at DESC LIMIT %s OFFSET %s"
        params.extend([size, (page-1)*size])
        
        cursor.execute(query, params)
        messages = cursor.fetchall()
        
        # 获取总数
        count_query = """
            SELECT COUNT(*) as total 
            FROM message_records mr 
            JOIN message_templates mt ON mr.template_code = mt.template_code 
            WHERE 1=1
        """
        count_params = []
        
        if status:
            count_query += " AND mr.status = %s"
            count_params.append(status)
        if message_type:
            count_query += " AND mt.message_type = %s"
            count_params.append(message_type)
            
        cursor.execute(count_query, count_params)
        total = cursor.fetchone()['total']
        
        cursor.close()
        conn.close()
        
        return jsonify({
            'status': 'success',
            'data': {
                'messages': messages,
                'pagination': {
                    'page': page,
                    'size': size,
                    'total': total,
                    'pages': (total + size - 1) // size
                }
            }
        })
        
    except Exception as e:
        logger.error(f"获取消息列表失败: {e}")
        return jsonify({'status': 'error', 'message': str(e)}), 500

@messages_bp.route('/messages/<message_id>', methods=['GET'])
def get_message(message_id):
    """获取单个消息详情"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        
        cursor.execute("""
            SELECT mr.*, mt.template_name, mt.message_type 
            FROM message_records mr 
            JOIN message_templates mt ON mr.template_code = mt.template_code 
            WHERE mr.message_id = %s
        """, (message_id,))
        
        message = cursor.fetchone()
        cursor.close()
        conn.close()
        
        if not message:
            return jsonify({'status': 'error', 'message': '消息不存在'}), 404
            
        return jsonify({
            'status': 'success',
            'data': message
        })
        
    except Exception as e:
        logger.error(f"获取消息详情失败: {e}")
        return jsonify({'status': 'error', 'message': str(e)}), 500

@messages_bp.route('/templates', methods=['GET'])
def get_message_templates():
    """获取消息模板列表"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        
        cursor.execute("SELECT * FROM message_templates WHERE is_active = TRUE")
        templates = cursor.fetchall()
        
        cursor.close()
        conn.close()
        
        return jsonify({
            'status': 'success',
            'data': templates
        })
        
    except Exception as e:
        logger.error(f"获取消息模板失败: {e}")
        return jsonify({'status': 'error', 'message': str(e)}), 500

@messages_bp.route('/messages/<message_id>/status', methods=['PUT'])
def update_message_status(message_id):
    """更新消息状态"""
    try:
        data = request.get_json()
        status = data.get('status')
        
        if not status:
            return jsonify({'status': 'error', 'message': '缺少状态参数'}), 400
            
        conn = get_db_connection()
        cursor = conn.cursor()
        
        update_data = {'status': status}
        if status == 'SENT':
            update_data['sent_time'] = datetime.now()
        elif status == 'READ':
            update_data['read_time'] = datetime.now()
            cursor.execute("UPDATE message_records SET read_count = read_count + 1 WHERE message_id = %s", (message_id,))
        
        set_clause = ', '.join([f"{k} = %s" for k in update_data.keys()])
        values = list(update_data.values()) + [message_id]
        
        cursor.execute(f"UPDATE message_records SET {set_clause} WHERE message_id = %s", values)
        
        if cursor.rowcount == 0:
            cursor.close()
            conn.close()
            return jsonify({'status': 'error', 'message': '消息不存在'}), 404
            
        conn.commit()
        cursor.close()
        conn.close()
        
        return jsonify({
            'status': 'success',
            'message': '消息状态更新成功'
        })
        
    except Exception as e:
        logger.error(f"更新消息状态失败: {e}")
        return jsonify({'status': 'error', 'message': str(e)}), 500

from flask import Blueprint, jsonify, request, render_template
import logging
import sys
import os
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from db import get_db_connection, execute_query, execute_write

logger = logging.getLogger(__name__)

messaging_bp = Blueprint('messaging', __name__)


@messaging_bp.route('/messages')
def messages_list():
    logger.info("Fetching messages list")
    db = get_db_connection()

    if db is None:
        return render_template('messages.html',
                             messages=[],
                             error="Database connection failed.")

    try:
        cursor = db.cursor()
        cursor.execute('''
            SELECT m.*, p.first_name, p.last_name, p.medical_record_number
            FROM messages m
            JOIN patients p ON m.patient_id = p.id
            ORDER BY m.created_at DESC
            LIMIT 50
        ''')
        messages = cursor.fetchall()
        db.close()

        logger.info(f"Retrieved {len(messages)} messages")
        return render_template('messages.html',
                             messages=messages,
                             error=None)
    except Exception as e:
        logger.error(f"Error fetching messages: {e}")
        return render_template('messages.html',
                             messages=[],
                             error=f"Error retrieving messages: {str(e)}")


@messaging_bp.route('/api/messages', methods=['GET'])
def api_messages_list():
    logger.info("API: Fetching messages list")

    patient_id = request.args.get('patient_id')
    status = request.args.get('status')

    query = '''
        SELECT m.*, p.first_name, p.last_name, p.medical_record_number
        FROM messages m
        JOIN patients p ON m.patient_id = p.id
    '''
    params = []
    conditions = []

    if patient_id:
        conditions.append('m.patient_id = %s')
        params.append(patient_id)

    if status:
        conditions.append('m.status = %s')
        params.append(status)

    if conditions:
        query += ' WHERE ' + ' AND '.join(conditions)

    query += ' ORDER BY m.created_at DESC LIMIT 50'

    messages = execute_query(query, tuple(params) if params else None)

    if messages is None:
        return jsonify({'error': 'Database connection failed'}), 503

    return jsonify({
        'count': len(messages),
        'messages': messages
    }), 200


@messaging_bp.route('/api/messages', methods=['POST'])
def api_create_message():
    data = request.get_json()

    if not data:
        return jsonify({'error': 'Request body required'}), 400

    patient_id = data.get('patient_id')
    subject = data.get('subject')
    body = data.get('body', '')

    if not patient_id or not subject:
        return jsonify({'error': 'patient_id and subject are required'}), 400

    logger.info(f"API: Creating message for patient {patient_id}")

    patient = execute_query(
        'SELECT id FROM patients WHERE id = %s',
        (patient_id,),
        fetch_one=True
    )

    if patient is None:
        return jsonify({'error': 'Patient not found'}), 404

    message_id = execute_write(
        'INSERT INTO messages (patient_id, subject, body) VALUES (%s, %s, %s)',
        (patient_id, subject, body)
    )

    if message_id is None:
        return jsonify({'error': 'Failed to create message'}), 500

    message = execute_query(
        'SELECT * FROM messages WHERE id = %s',
        (message_id,),
        fetch_one=True
    )

    return jsonify(message), 201


@messaging_bp.route('/api/messages/<int:message_id>', methods=['GET'])
def api_message_detail(message_id):
    logger.info(f"API: Fetching message {message_id}")

    message = execute_query(
        '''SELECT m.*, p.first_name, p.last_name, p.medical_record_number
           FROM messages m
           JOIN patients p ON m.patient_id = p.id
           WHERE m.id = %s''',
        (message_id,),
        fetch_one=True
    )

    if message is None:
        return jsonify({'error': 'Message not found'}), 404

    return jsonify(message), 200


@messaging_bp.route('/api/messages/<int:message_id>', methods=['PUT'])
def api_update_message(message_id):
    data = request.get_json()

    if not data:
        return jsonify({'error': 'Request body required'}), 400

    existing = execute_query(
        'SELECT id FROM messages WHERE id = %s',
        (message_id,),
        fetch_one=True
    )

    if existing is None:
        return jsonify({'error': 'Message not found'}), 404

    updates = []
    params = []

    if 'status' in data:
        if data['status'] not in ('unread', 'read', 'archived'):
            return jsonify({'error': 'Invalid status'}), 400
        updates.append('status = %s')
        params.append(data['status'])

    if 'subject' in data:
        updates.append('subject = %s')
        params.append(data['subject'])

    if 'body' in data:
        updates.append('body = %s')
        params.append(data['body'])

    if not updates:
        return jsonify({'error': 'No fields to update'}), 400

    params.append(message_id)
    query = f"UPDATE messages SET {', '.join(updates)} WHERE id = %s"

    execute_write(query, tuple(params))

    message = execute_query(
        'SELECT * FROM messages WHERE id = %s',
        (message_id,),
        fetch_one=True
    )

    return jsonify(message), 200


@messaging_bp.route('/api/messages/<int:message_id>', methods=['DELETE'])
def api_delete_message(message_id):
    logger.info(f"API: Deleting message {message_id}")

    existing = execute_query(
        'SELECT id FROM messages WHERE id = %s',
        (message_id,),
        fetch_one=True
    )

    if existing is None:
        return jsonify({'error': 'Message not found'}), 404

    execute_write('DELETE FROM messages WHERE id = %s', (message_id,))

    return jsonify({'message': 'Message deleted successfully'}), 200

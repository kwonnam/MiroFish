"""
웹 리서치 API 엔드포인트
"""

from flask import request, jsonify
from . import research_bp
from ..services.web_researcher import start_research_task, get_research_task


@research_bp.route('/start', methods=['POST'])
def start_research():
    data = request.get_json()
    topic = (data.get('topic') or '').strip()
    if not topic:
        return jsonify({'success': False, 'error': '주제를 입력하세요'}), 400
    extra_queries = data.get('extra_queries', [])
    task_id = start_research_task(topic, extra_queries)
    return jsonify({'success': True, 'task_id': task_id})


@research_bp.route('/status/<task_id>', methods=['GET'])
def check_status(task_id):
    task = get_research_task(task_id)
    if not task:
        return jsonify({'success': False, 'error': '태스크를 찾을 수 없습니다'}), 404
    return jsonify({
        'success': True,
        'status': task['status'],
        'progress': task['progress'],
        'result': task['result'] if task['status'] == 'completed' else None,
        'error': task['error']
    })

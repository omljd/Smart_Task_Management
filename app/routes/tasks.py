from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from ..models.task import Task
from .. import db, socketio
from ..services.analytics import get_task_stats

tasks_bp = Blueprint('tasks', __name__)

@tasks_bp.route('/tasks', methods=['GET'])
@login_required
def get_tasks():
    tasks = Task.query.filter_by(user_id=current_user.id).all()
    return jsonify([t.to_dict() for t in tasks])

@tasks_bp.route('/tasks', methods=['POST'])
@login_required
def add_task():
    data = request.json
    new_task = Task(
        user_id=current_user.id,
        title=data.get('title'),
        description=data.get('description'),
        priority=data.get('priority', 'Medium'),
        status='Pending'
    )
    db.session.add(new_task)
    db.session.commit()
    
    # Notify via WebSocket
    socketio.emit('task_update', {'action': 'added', 'task': new_task.to_dict()}, room=f'user_{current_user.id}')
    
    return jsonify(new_task.to_dict()), 201

@tasks_bp.route('/tasks/<int:task_id>', methods=['PUT'])
@login_required
def update_task(task_id):
    task = Task.query.filter_by(id=task_id, user_id=current_user.id).first_or_404()
    data = request.json
    
    task.title = data.get('title', task.title)
    task.description = data.get('description', task.description)
    task.priority = data.get('priority', task.priority)
    task.status = data.get('status', task.status)
    
    db.session.commit()
    
    socketio.emit('task_update', {'action': 'updated', 'task': task.to_dict()}, room=f'user_{current_user.id}')
    
    return jsonify(task.to_dict())

@tasks_bp.route('/tasks/<int:task_id>', methods=['DELETE'])
@login_required
def delete_task(task_id):
    task = Task.query.filter_by(id=task_id, user_id=current_user.id).first_or_404()
    db.session.delete(task)
    db.session.commit()
    
    socketio.emit('task_update', {'action': 'deleted', 'task_id': task_id}, room=f'user_{current_user.id}')
    
    return jsonify({'message': 'Task deleted'})

@tasks_bp.route('/stats', methods=['GET'])
@login_required
def get_stats():
    tasks = Task.query.filter_by(user_id=current_user.id).all()
    stats = get_task_stats(tasks)
    return jsonify(stats)

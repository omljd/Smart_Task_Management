from flask import Blueprint, render_template
from flask_login import login_required, current_user
from flask_socketio import join_room
from .. import socketio
from ..models.task import Task
from ..services.analytics import get_task_stats

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
@main_bp.route('/dashboard')
@login_required
def dashboard():
    tasks = Task.query.filter_by(user_id=current_user.id).order_by(Task.created_at.desc()).all()
    stats = get_task_stats(tasks)
    return render_template('dashboard.html', tasks=tasks, stats=stats)

@socketio.on('join')
def on_join(data):
    if current_user.is_authenticated:
        room = f'user_{current_user.id}'
        join_room(room)
        print(f"User {current_user.username} joined room {room}")

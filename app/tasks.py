from flask import Blueprint, request, jsonify, render_template
from flask_login import login_required, current_user
from app import db, socketio
from app.models import Task
from app.analytics import get_analytics
from flask_socketio import emit

tasks = Blueprint('tasks', __name__)

@tasks.route('/dashboard')
@login_required
def dashboard():
    user_tasks = Task.query.filter_by(user_id=current_user.id).all()
    analytics  = get_analytics(current_user.id)
    return render_template('dashboard.html', tasks=user_tasks, analytics=analytics)

@tasks.route('/api/tasks', methods=['GET'])
@login_required
def get_tasks():
    user_tasks = Task.query.filter_by(user_id=current_user.id).all()
    return jsonify([t.to_dict() for t in user_tasks]), 200

@tasks.route('/api/tasks', methods=['POST'])
@login_required
def add_task():
    data = request.get_json()
    task = Task(
        title       = data.get('title'),
        description = data.get('description', ''),
        priority    = data.get('priority', 'medium'),
        status      = data.get('status', 'pending'),
        user_id     = current_user.id
    )
    db.session.add(task)
    db.session.commit()
    socketio.emit('task_update', {'action': 'added', 'task': task.to_dict()})
    return jsonify({'message': 'Task added', 'task': task.to_dict()}), 201

@tasks.route('/api/tasks/<int:task_id>', methods=['PUT'])
@login_required
def update_task(task_id):
    task = Task.query.filter_by(id=task_id, user_id=current_user.id).first_or_404()
    data = request.get_json()
    task.title       = data.get('title', task.title)
    task.description = data.get('description', task.description)
    task.priority    = data.get('priority', task.priority)
    task.status      = data.get('status', task.status)
    db.session.commit()
    socketio.emit('task_update', {'action': 'updated', 'task': task.to_dict()})
    return jsonify({'message': 'Task updated', 'task': task.to_dict()}), 200

@tasks.route('/api/tasks/<int:task_id>', methods=['DELETE'])
@login_required
def delete_task(task_id):
    task = Task.query.filter_by(id=task_id, user_id=current_user.id).first_or_404()
    db.session.delete(task)
    db.session.commit()
    socketio.emit('task_update', {'action': 'deleted', 'task_id': task_id})
    return jsonify({'message': 'Task deleted'}), 200

@socketio.on('connect')
def on_connect():
    emit('connected', {'message': 'WebSocket connected'})
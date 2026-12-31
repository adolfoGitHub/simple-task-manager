from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from app.models import Task
from app import db

main = Blueprint('main', __name__)

@main.route('/')
@login_required
def index():
    tasks = Task.query.filter_by(user_id=current_user.id).all()
    return render_template('tasks.html', tasks=tasks)

@main.route('/add', methods=['POST'])
@login_required
def add_task():
    title = request.form.get('title')
    description = request.form.get('description')
    due_date = request.form.get('due_date')
    status = request.form.get('status', 'Pending')

    if not title:
        flash('Title is required!', 'error')
        return redirect(url_for('main.index'))

    new_task = Task(
        title=title,
        description=description,
        due_date=due_date,
        status=status,
        user_id=current_user.id
    )
    db.session.add(new_task)
    db.session.commit()
    flash('Task added successfully!', 'success')
    return redirect(url_for('main.index'))

@main.route('/update/<int:task_id>', methods=['POST'])
@login_required
def update_task(task_id):
    task = Task.query.get_or_404(task_id)
    if task.user_id != current_user.id:
        flash('Not authorized!', 'error')
        return redirect(url_for('main.index'))

    task.title = request.form.get('title', task.title)
    task.description = request.form.get('description', task.description)
    task.due_date = request.form.get('due_date', task.due_date)
    task.status = request.form.get('status', task.status)
    db.session.commit()
    flash('Task updated!', 'success')
    return redirect(url_for('main.index'))

@main.route('/delete/<int:task_id>')
@login_required
def delete_task(task_id):
    task = Task.query.get_or_404(task_id)
    if task.user_id != current_user.id:
        flash('Not authorized!', 'error')
        return redirect(url_for('main.index'))

    db.session.delete(task)
    db.session.commit()
    flash('Task deleted!', 'success')
    return redirect(url_for('main.index'))

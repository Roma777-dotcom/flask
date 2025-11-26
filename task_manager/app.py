from flask import Flask, render_template, request, redirect, url_for, flash
from datetime import datetime
import os

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'


tasks = [
    {
        'id': 1,
        'title': 'Изучить Flask',
        'description': 'Освоить основы веб-разработки на Flask',
        'priority': 'high',
        'status': 'completed',
        'created_at': '2025-12-15',
        'due_date': '2025-12-20'
    },
    {
        'id': 2,
        'title': 'Создать ToDo приложение',
        'description': 'Разработать веб-приложение для управления задачами',
        'priority': 'medium',
        'status': 'in_progress',
        'created_at': '2025-11-25',
        'due_date': '2025-11-28'
    },
    {
        'id': 3,
        'title': 'Деплой проекта',
        'description': 'Развернуть приложение на сервере',
        'priority': 'low',
        'status': 'pending',
        'created_at': '2025-12-17',
        'due_date': '2025-12-20'
    }
]

@app.route('/')
def index():
    return render_template('index.html', tasks=tasks)

@app.route('/create', methods=['GET', 'POST'])
def create_task():
    if request.method == 'POST':
        
        title = request.form.get('title')
        description = request.form.get('description')
        priority = request.form.get('priority')
        due_date = request.form.get('due_date')
        
        
        new_task = {
            'id': len(tasks) + 1,
            'title': title,
            'description': description,
            'priority': priority,
            'status': 'pending',
            'created_at': datetime.now().strftime('%Y-%m-%d'),
            'due_date': due_date
        }
        
        tasks.append(new_task)
        flash('Задача успешно создана!', 'success')
        return redirect(url_for('index'))
    
    return render_template('create_task.html')

if __name__ == '__main__':
    app.run(debug=True)
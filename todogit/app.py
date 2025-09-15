from flask import Flask, render_template_string, request, redirect, url_for

app = Flask(__name__)

# A simple list to store our to-do items
tasks = []

# HTML for the main page
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>To-Do List</title>
    <style>
        body { font-family: sans-serif; max-width: 600px; margin: auto; padding: 20px; }
        .task-list li { list-style: none; padding: 10px; border-bottom: 1px solid #eee; display: flex; justify-content: space-between; align-items: center; }
        .completed { text-decoration: line-through; color: gray; }
        .delete-btn { background: none; border: none; color: red; cursor: pointer; }
        .add-task { display: flex; margin-top: 20px; }
        .add-task input { flex: 1; padding: 10px; }
        .add-task button { padding: 10px; }
    </style>
</head>
<body>
    <h1>My To-Do List</h1>

    <div class="add-task">
        <form action="/" method="post">
            <input type="text" name="task" placeholder="Add a new task" required>
            <button type="submit">Add</button>
        </form>
    </div>

    <ul class="task-list">
        {% for task in tasks %}
            <li class="{{ 'completed' if task.get('completed') }}">
                <span>{{ task.get('name') }}</span>
                <div>
                    <a href="{{ url_for('toggle_complete', task_id=loop.index0) }}">Done</a> |
                    <a href="{{ url_for('delete_task', task_id=loop.index0) }}" class="delete-btn">X</a>
                </div>
            </li>
        {% endfor %}
    </ul>
</body>
</html>
"""

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        task_name = request.form['task']
        tasks.append({'name': task_name, 'completed': False})
        return redirect(url_for('index'))
    
    return render_template_string(HTML_TEMPLATE, tasks=tasks)

@app.route('/toggle/<int:task_id>')
def toggle_complete(task_id):
    if 0 <= task_id < len(tasks):
        tasks[task_id]['completed'] = not tasks[task_id]['completed']
    return redirect(url_for('index'))

@app.route('/delete/<int:task_id>')
def delete_task(task_id):
    if 0 <= task_id < len(tasks):
        tasks.pop(task_id)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
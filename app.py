from flask import Flask, request, redirect, render_template_string

app = Flask(__name__)

tasks = []

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Student Task Manager</title>
    <style>
        body {
            font-family: Arial;
            background: #eef2f7;
            text-align: center;
            padding: 40px;
        }
        .container {
            background: white;
            padding: 25px;
            max-width: 500px;
            margin: auto;
            border-radius: 12px;
        }
        input, button {
            padding: 10px;
            margin: 5px;
        }
        li {
            margin: 15px;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>Student Task Manager</h1>
        <form action="/add" method="POST">
            <input name="task" placeholder="Enter your task" required>
            <button>Add Task</button>
        </form>
        <h2>My Tasks</h2>
        <ul>
        {% for task in tasks %}
            <li>
                {{ task.name }}
                {% if not task.done %}
                <a href="/complete/{{ loop.index0 }}">Complete</a>
                {% else %}
                (Completed)
                {% endif %}
                <a href="/delete/{{ loop.index0 }}">Delete</a>
            </li>
        {% endfor %}
        </ul>
    </div>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML, tasks=tasks)

@app.route("/add", methods=["POST"])
def add_task():
    task = request.form.get("task", "").strip()
    if task:
        tasks.append({"name": task, "done": False})
    return redirect("/")

@app.route("/complete/<int:index>")
def complete_task(index):
    if 0 <= index < len(tasks):
        tasks[index]["done"] = True
    return redirect("/")

@app.route("/delete/<int:index>")
def delete_task(index):
    if 0 <= index < len(tasks):
        tasks.pop(index)
    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
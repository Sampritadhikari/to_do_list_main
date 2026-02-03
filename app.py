from flask import Flask, render_template, request, redirect
import json
from datetime import datetime

app = Flask(__name__)
DATA_FILE = "tasks.json"


def load_tasks():
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except:
        return []


def save_tasks(tasks):
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=4)


@app.route("/", methods=["GET", "POST"])
def index():
    tasks = load_tasks()

    if request.method == "POST":

        # Clear all tasks
        if "clear_all" in request.form:
            save_tasks([])
            return redirect("/")

        # Toggle checkbox
        if "toggle" in request.form:
            idx = int(request.form["toggle"])
            tasks[idx]["done"] = not tasks[idx]["done"]
            save_tasks(tasks)
            return redirect("/")

        # Add new task with user selected date & time
        task_text = request.form.get("task")
        task_time = request.form.get("task_time")

        if task_text and task_time:
            readable_time = datetime.strptime(
                task_time, "%Y-%m-%dT%H:%M"
            ).strftime("%d %b %Y | %I:%M %p")

            tasks.append({
                "task": task_text,
                "time": readable_time,
                "done": False
            })
            save_tasks(tasks)

        return redirect("/")

    return render_template("index.html", tasks=tasks)


@app.route("/delete/<int:id>")
def delete(id):
    tasks = load_tasks()
    if 0 <= id < len(tasks):
        tasks.pop(id)
        save_tasks(tasks)
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)

from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///tasks.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev")

db = SQLAlchemy(app)

class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    notes = db.Column(db.Text, nullable=True)
    priority = db.Column(db.String(10), default="Medium")  # Low, Medium, High
    due = db.Column(db.Date, nullable=True)
    done = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<Task {self.id} {self.title!r}>"

with app.app_context():
    db.create_all()

@app.route("/", methods=["GET"])
def index():
    sort = request.args.get("sort", "created_at_desc")
    q = request.args.get("q", "").strip()

    query = Task.query

    if q:
        like = f"%{q}%"
        query = query.filter(db.or_(Task.title.ilike(like), Task.notes.ilike(like)))

    if sort == "priority":
        order = db.case((Task.priority == "High", 0), (Task.priority == "Medium", 1), else_=2)
        query = query.order_by(order, Task.due.is_(None), Task.due.asc())
    elif sort == "due":
        query = query.order_by(Task.due.is_(None), Task.due.asc())
    elif sort == "created_at_asc":
        query = query.order_by(Task.created_at.asc())
    else:  # created_at_desc
        query = query.order_by(Task.created_at.desc())

    tasks = query.all()
    counts = {
        "all": Task.query.count(),
        "open": Task.query.filter_by(done=False).count(),
        "done": Task.query.filter_by(done=True).count(),
    }
    return render_template("index.html", tasks=tasks, counts=counts, sort=sort, q=q)

@app.route("/add", methods=["POST"])
def add():
    title = request.form.get("title", "").strip()
    notes = request.form.get("notes", "").strip() or None
    priority = request.form.get("priority", "Medium")
    due_raw = request.form.get("due", "").strip()
    if not title:
        flash("Please enter a task title.", "error")
        return redirect(url_for("index"))
    due = None
    if due_raw:
        try:
            due = datetime.strptime(due_raw, "%Y-%m-%d").date()
        except ValueError:
            flash("Invalid due date format.", "error")

    task = Task(title=title, notes=notes, priority=priority, due=due)
    db.session.add(task)
    db.session.commit()
    flash("Task added.", "ok")
    return redirect(url_for("index"))

@app.route("/toggle/<int:task_id>", methods=["POST"])
def toggle(task_id):
    task = Task.query.get_or_404(task_id)
    task.done = not task.done
    db.session.commit()
    return redirect(url_for("index"))

@app.route("/delete/<int:task_id>", methods=["POST"])
def delete(task_id):
    task = Task.query.get_or_404(task_id)
    db.session.delete(task)
    db.session.commit()
    flash("Task deleted.", "ok")
    return redirect(url_for("index"))

@app.route("/edit/<int:task_id>", methods=["POST"])
def edit(task_id):
    task = Task.query.get_or_404(task_id)
    title = request.form.get("title", "").strip()
    notes = request.form.get("notes", "").strip() or None
    priority = request.form.get("priority", "Medium")
    due_raw = request.form.get("due", "").strip()
    if not title:
        flash("Title is required.", "error")
        return redirect(url_for("index"))

    due = None
    if due_raw:
        try:
            due = datetime.strptime(due_raw, "%Y-%m-%d").date()
        except ValueError:
            flash("Invalid due date.", "error")

    task.title = title
    task.notes = notes
    task.priority = priority
    task.due = due
    db.session.commit()
    flash("Task updated.", "ok")
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)

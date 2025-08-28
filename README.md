# 📝 Flask To‑Do List (Python)

A simple, clean To‑Do List web app built with **Flask** and **SQLite**. Supports add, edit, toggle done, delete, search, sort, priorities, and due dates.

## ✅ Features
- Add tasks with notes, priority (Low/Medium/High), and due date
- Mark tasks as done/undone
- Edit or delete tasks
- Search and sort (Newest, Oldest, Priority, Due date)
- Stats for All / Open / Done
- SQLite database (auto‑created)

## 🚀 How to run (Linux/macOS/Windows)
1. Make sure Python 3.10+ is installed.
2. (Recommended) Create a virtual environment:
   ```bash
   python3 -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Start the app:
   ```bash
   python app.py
   ```
5. Open your browser at: http://localhost:5000

## 🧩 Project structure
```
todo_flask_app/
├── app.py
├── requirements.txt
├── templates/
│   └── index.html
└── static/
    └── style.css
```

## 🔒 Optional
Set a secret key for sessions/flash messages:
```bash
export SECRET_KEY="anything-secret"
```

## 🛠 Troubleshooting
- If the port is in use, change it in `app.py` (`port=5000` -> another number).
- To reset data, delete the `tasks.db` file while the app is stopped.

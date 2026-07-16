# 📋 To-Do List & Reminders

A desktop task manager built with **Python** and **tkinter** — no external libraries required.

## Features

- ➕ Add tasks with a title, due date/time, and priority level
- ✅ Mark tasks as done / undo completion
- 🗑️ Delete individual tasks or clear all completed ones
- 🔍 Filter tasks by: All, Pending, Done, Overdue
- ⏰ Automatic reminder pop-ups when a task's due time arrives
- 📊 Live stats — total, completed, and overdue counts
- 🔴 Colour-coded list: red = overdue, orange = high priority, grey = done

## Concepts Used

| Concept | Where it appears |
|---|---|
| `Listbox` widget | Displays all tasks with colour coding |
| `Entry` widget | Task title and due date input fields |
| `Button` / `Radiobutton` | Add, delete, filter, mark done |
| `ttk.Combobox` | Priority selector (Low / Medium / High) |
| Python `list` of dicts | In-memory task storage |
| `datetime` module | Due date parsing and overdue detection |
| `threading` module | Background reminder threads |
| `messagebox` | Alerts and confirmations |
| `after()` method | Auto-refresh loop every 60 seconds |

## How to Run

**Requirements:** Python 3.x (tkinter is included by default)

```bash
# Clone the repository
git clone https://github.com/<your-username>/todo-list-app.git
cd todo-list-app

# Run the app
python todo_app.py
```

> On Linux, if tkinter is missing: `sudo apt install python3-tk`

## How to Use

1. Type a task title in the input box.
2. Optionally enter a due date in `YYYY-MM-DD HH:MM` format (e.g. `2025-06-15 09:00`).
3. Choose a priority: Low, Medium, or High.
4. Click **Add task** (or press Enter).
5. Select a task and click **✓ Mark done** or **🗑 Delete**.
6. Use the filter buttons to view Pending, Done, or Overdue tasks.
7. A pop-up reminder will appear automatically when a task is due.

## Screenshot

> *<img width="959" height="498" alt="image" src="https://github.com/user-attachments/assets/babeeb90-5660-4e96-b99b-c171dfa7a7e3" />
(Add a screenshot of your running app here)*

## Project Structure

```
todo-list-app/
├── pythonrepository.py   # Main application
└── README.md     # Project documentation
```

## Author

vaka lakshmi geeta sree  
First Year — to do list and remainders



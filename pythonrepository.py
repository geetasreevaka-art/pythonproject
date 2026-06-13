import tkinter as tk
from tkinter import messagebox, ttk
import datetime
import threading
import time


# ── Data storage ──────────────────────────────────────────────
tasks = []   # list of dicts: {title, due, priority, done}


# ── Helper functions ──────────────────────────────────────────
def add_task():
    title = entry_task.get().strip()
    if not title:
        messagebox.showwarning("Empty task", "Please enter a task title.")
        return

    due_str = entry_due.get().strip()
    due = None
    if due_str:
        try:
            due = datetime.datetime.strptime(due_str, "%Y-%m-%d %H:%M")
        except ValueError:
            messagebox.showerror("Invalid date", "Use format: YYYY-MM-DD HH:MM")
            return

    priority = combo_priority.get()
    task = {"title": title, "due": due, "priority": priority, "done": False}
    tasks.append(task)

    entry_task.delete(0, tk.END)
    entry_due.delete(0, tk.END)
    combo_priority.set("Medium")

    refresh_list()

    # Schedule reminder if due time is set
    if due:
        threading.Thread(target=remind_later, args=(task,), daemon=True).start()


def delete_task():
    selected = listbox.curselection()
    if not selected:
        messagebox.showinfo("No selection", "Please select a task to delete.")
        return
    idx = selected[0]
    visible = get_visible_tasks()
    tasks.remove(visible[idx])
    refresh_list()


def toggle_done():
    selected = listbox.curselection()
    if not selected:
        messagebox.showinfo("No selection", "Please select a task to mark.")
        return
    idx = selected[0]
    visible = get_visible_tasks()
    task = visible[idx]
    task["done"] = not task["done"]
    refresh_list()


def clear_tasks():
    if messagebox.askyesno("Clear all", "Delete ALL tasks?"):
        tasks.clear()
        refresh_list()


def clear_done():
    tasks[:] = [t for t in tasks if not t["done"]]
    refresh_list()


def get_visible_tasks():
    f = filter_var.get()
    now = datetime.datetime.now()
    if f == "Pending":
        return [t for t in tasks if not t["done"]]
    elif f == "Done":
        return [t for t in tasks if t["done"]]
    elif f == "Overdue":
        return [t for t in tasks if not t["done"] and t["due"] and t["due"] < now]
    return list(tasks)


def refresh_list():
    listbox.delete(0, tk.END)
    now = datetime.datetime.now()
    visible = get_visible_tasks()

    for task in visible:
        overdue = not task["done"] and task["due"] and task["due"] < now
        status  = "✓" if task["done"] else ("!" if overdue else "•")
        due_str = task["due"].strftime("%b %d %H:%M") if task["due"] else "No due date"
        line    = f"  {status}  [{task['priority']}]  {task['title']}  —  {due_str}"
        listbox.insert(tk.END, line)

        # Colour coding
        if task["done"]:
            listbox.itemconfig(tk.END, fg="gray")
        elif overdue:
            listbox.itemconfig(tk.END, fg="red")
        elif task["priority"] == "High":
            listbox.itemconfig(tk.END, fg="orange")
        else:
            listbox.itemconfig(tk.END, fg="black")

    # Update stats
    total   = len(tasks)
    done    = sum(1 for t in tasks if t["done"])
    overdue = sum(1 for t in tasks if not t["done"] and t["due"] and t["due"] < now)
    lbl_stats.config(text=f"Total: {total}   Completed: {done}   Overdue: {overdue}")


def remind_later(task):
    """Background thread — alerts user when task is due."""
    while True:
        now = datetime.datetime.now()
        if task["due"] and not task["done"]:
            diff = (task["due"] - now).total_seconds()
            if -60 < diff <= 60:          # fire within a 1-min window
                root.after(0, lambda t=task: messagebox.showinfo(
                    "⏰ Reminder", f"Task due now:\n\n{t['title']}"))
                break
            if diff < -60:
                break                     # already past, stop thread
        time.sleep(30)


# ── Build GUI ─────────────────────────────────────────────────
root = tk.Tk()
root.title("To-Do List & Reminders")
root.geometry("700x560")
root.resizable(True, True)
root.configure(bg="lightyellow")

FONT       = ("Segoe UI", 10)
FONT_BOLD  = ("Segoe UI", 10, "bold")
FONT_TITLE = ("Segoe UI", 14, "bold")
BG         = "lightyellow"
CARD       = "white"
ACCENT     = "steelblue"

# ── Title bar ─────────────────────────────────────────────────
frm_title = tk.Frame(root, bg=ACCENT, pady=10)
frm_title.pack(fill=tk.X)
tk.Label(frm_title, text="📋  To-Do List & Reminders",
         font=("Segoe UI", 14, "bold"), bg=ACCENT, fg="white").pack()

# ── Input area ────────────────────────────────────────────────
frm_input = tk.Frame(root, bg=CARD, padx=16, pady=12,
                     relief=tk.FLAT, bd=0)
frm_input.pack(fill=tk.X, padx=12, pady=(10, 4))

tk.Label(frm_input, text="Task title", font=FONT_BOLD, bg=CARD).grid(
    row=0, column=0, sticky="w")
tk.Label(frm_input, text="Due (YYYY-MM-DD HH:MM)", font=FONT_BOLD, bg=CARD).grid(
    row=0, column=1, sticky="w", padx=(12, 0))
tk.Label(frm_input, text="Priority", font=FONT_BOLD, bg=CARD).grid(
    row=0, column=2, sticky="w", padx=(12, 0))

entry_task = tk.Entry(frm_input, font=FONT, width=30)
entry_task.grid(row=1, column=0, sticky="ew", pady=4)
entry_task.bind("<Return>", lambda e: add_task())

entry_due = tk.Entry(frm_input, font=FONT, width=20)
entry_due.grid(row=1, column=1, sticky="ew", pady=4, padx=(12, 0))

combo_priority = ttk.Combobox(frm_input, values=["Low", "Medium", "High"],
                               state="readonly", width=9, font=FONT)
combo_priority.set("Medium")
combo_priority.grid(row=1, column=2, padx=(12, 0), pady=4)

frm_input.columnconfigure(0, weight=3)
frm_input.columnconfigure(1, weight=2)

# ── Buttons row ───────────────────────────────────────────────
frm_btns = tk.Frame(root, bg=BG, padx=12)
frm_btns.pack(fill=tk.X, pady=4)

def make_btn(parent, text, cmd, color="steelblue"):
    return tk.Button(parent, text=text, command=cmd, font=FONT,
                     bg=color, fg="white", relief=tk.FLAT,
                     padx=12, pady=5, cursor="hand2",
                     activebackground=color, activeforeground="white")

make_btn(frm_btns, "➕  Add task",    add_task).pack(side=tk.LEFT, padx=(0,6))
make_btn(frm_btns, "✓  Mark done",   toggle_done, "green").pack(side=tk.LEFT, padx=6)
make_btn(frm_btns, "🗑  Delete",      delete_task, "red").pack(side=tk.LEFT, padx=6)
make_btn(frm_btns, "Clear done",     clear_done,  "gray").pack(side=tk.LEFT, padx=6)
make_btn(frm_btns, "Clear all",      clear_tasks, "dimgray").pack(side=tk.LEFT, padx=6)

# ── Filter row ────────────────────────────────────────────────
frm_filter = tk.Frame(root, bg=BG, padx=12)
frm_filter.pack(fill=tk.X, pady=(2, 6))

tk.Label(frm_filter, text="Filter:", font=FONT_BOLD, bg=BG).pack(side=tk.LEFT)
filter_var = tk.StringVar(value="All")
for opt in ["All", "Pending", "Done", "Overdue"]:
    tk.Radiobutton(frm_filter, text=opt, variable=filter_var, value=opt,
                   font=FONT, bg=BG, command=refresh_list).pack(side=tk.LEFT, padx=6)

# ── Task listbox ──────────────────────────────────────────────
frm_list = tk.Frame(root, bg=BG, padx=12)
frm_list.pack(fill=tk.BOTH, expand=True)

scrollbar = tk.Scrollbar(frm_list)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

listbox = tk.Listbox(frm_list, font=("Courier New", 10), yscrollcommand=scrollbar.set,
                     selectbackground=ACCENT, selectforeground="white",
                     activestyle="none", bd=0, relief=tk.FLAT,
                     highlightthickness=1, highlightcolor="lightgray",
                     bg=CARD)
listbox.pack(fill=tk.BOTH, expand=True)
scrollbar.config(command=listbox.yview)

# ── Stats bar ─────────────────────────────────────────────────
lbl_stats = tk.Label(root, text="Total: 0   Completed: 0   Overdue: 0",
                     font=FONT, bg="lightgray", fg="black", pady=5)
lbl_stats.pack(fill=tk.X)

# ── Auto-refresh every 60 s (updates overdue status) ─────────
def auto_refresh():
    refresh_list()
    root.after(60000, auto_refresh)

auto_refresh()
root.mainloop()

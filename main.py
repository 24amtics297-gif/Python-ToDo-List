import customtkinter as ctk
import json
import os

# ---------------- APP SETTINGS ----------------

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Smart Task Manager")
app.geometry("700x500")

# ---------------- TASK STORAGE ----------------

tasks = []

# ---------------- FUNCTIONS ----------------

def save_tasks():
    with open("tasks.json", "w") as file:
        json.dump(tasks, file)

def update_task_list():
    task_listbox.delete("1.0", "end")

    for index, task in enumerate(tasks, start=1):
        task_text = (
            f"{index}. "
            f"{task['task']} | "
            f"Priority: {task['priority']} | "
            f"Due: {task['due_date']}\n"
        )

        task_listbox.insert("end", task_text)

def load_tasks():
    global tasks

    if os.path.exists("tasks.json"):
        with open("tasks.json", "r") as file:
            tasks = json.load(file)

        update_task_list()

def add_task():
    task = task_entry.get()
    priority = priority_menu.get()
    due_date = date_entry.get()

    if task == "":
        return

    task_data = {
        "task": task,
        "priority": priority,
        "due_date": due_date
    }

    tasks.append(task_data)

    update_task_list()
    save_tasks()

    task_entry.delete(0, "end")
    date_entry.delete(0, "end")

def delete_last_task():
    if tasks:
        tasks.pop()
        update_task_list()
        save_tasks()

# ---------------- UI COMPONENTS ----------------

title_label = ctk.CTkLabel(
    app,
    text="SMART TASK MANAGER",
    font=("Arial", 24, "bold")
)

title_label.pack(pady=20)

task_entry = ctk.CTkEntry(
    app,
    width=300,
    placeholder_text="Enter Task"
)

task_entry.pack(pady=10)

priority_menu = ctk.CTkOptionMenu(
    app,
    values=["High", "Medium", "Low"]
)

priority_menu.pack(pady=10)

date_entry = ctk.CTkEntry(
    app,
    width=200,
    placeholder_text="Due Date"
)

date_entry.pack(pady=10)

add_button = ctk.CTkButton(
    app,
    text="Add Task",
    command=add_task
)

add_button.pack(pady=10)

delete_button = ctk.CTkButton(
    app,
    text="Delete Last Task",
    fg_color="red",
    command=delete_last_task
)

delete_button.pack(pady=10)

task_listbox = ctk.CTkTextbox(
    app,
    width=600,
    height=250
)

task_listbox.pack(pady=20)

# ---------------- LOAD SAVED TASKS ----------------

load_tasks()

# ---------------- RUN APP ----------------

app.mainloop()
import customtkinter as ctk
from tkinter import messagebox
from datetime import date

from database import create_table
from task_manager import (
    add_task,
    get_tasks,
    update_task,
    delete_task,
    complete_task,
    uncomplete_task
)

from task_dialog import TaskDialog
from edit_dialog import EditDialog
from dashboard import Dashboard


# Appearance
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


# Database
create_table()


# Main Window
window = ctk.CTk()
window.title("Parsina Task")
window.geometry("1000x700")
window.resizable(False, False)
window.configure(fg_color="#111827")


# Current Filter
current_filter = "Today"


# Refresh Dashboard
def refresh_tasks():
    all_tasks = get_tasks()

    if current_filter == "Today":
        tasks = [
            task for task in all_tasks
            if task[3] == date.today().isoformat() and task[4] == 0
        ]

    elif current_filter == "Completed":
        tasks = [task for task in all_tasks if task[4] == 1]

    else:
        tasks = [task for task in all_tasks if task[4] == 0]

    dashboard.update_dashboard(tasks, all_tasks)


# Add Task
def save_new_task(title, description, due_date):

    add_task(title, description, due_date)

    refresh_tasks()


# Complete / Undo
def toggle_task(task_id):

    tasks = get_tasks()

    for task in tasks:

        if task[0] == task_id:

            if task[4] == 1:
                uncomplete_task(task_id)

            else:
                complete_task(task_id)

            break

    refresh_tasks()


# Delete Task
def remove_task(task_id):

    answer = messagebox.askyesno(
        "Delete Task",
        "Are you sure you want to delete this task?"
    )

    if answer:

        delete_task(task_id)

        refresh_tasks()


# Edit Task
def open_edit_dialog(task_id):

    tasks = get_tasks()

    for task in tasks:

        if task[0] == task_id:

            EditDialog(
                window,
                task,
                save_edit_task
            )

            break


# Save Edited Task
def save_edit_task(
    task_id,
    title,
    description,
    due_date
):

    update_task(
        task_id,
        title,
        description,
        due_date
    )

    refresh_tasks()


# New Task Window
def open_new_task():

    TaskDialog(
        window,
        save_new_task
    )


# Change Filter
def change_filter(filter_name):

    global current_filter

    current_filter = filter_name

    dashboard.update_filter_title(filter_name)

    refresh_tasks()


# Create Dashboard
dashboard = Dashboard(
    window,
    open_new_task,
    change_filter,
    toggle_task,
    remove_task,
    open_edit_dialog
)


# Initial Display
dashboard.update_filter_title(current_filter)

refresh_tasks()


# Run Application
window.mainloop()
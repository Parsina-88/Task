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
    uncomplete_task,
    get_task_count
)
from task_dialog import TaskDialog
from edit_dialog import EditDialog
from task_item import TaskItem


# Appearance
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


# Database
create_table()


# Main Window
window = ctk.CTk()
window.title("Parsina Task")
window.geometry("900x600")
window.resizable(False, False)
window.configure(fg_color="#171717")


current_filter = "Today"


# Sidebar
sidebar = ctk.CTkFrame(
    window,
    width=220,
    height=600,
    fg_color="#202020",
    corner_radius=0
)
sidebar.place(x=0, y=0)


title = ctk.CTkLabel(
    sidebar,
    text="PARSINA\nTASKS",
    font=("Arial", 25, "bold"),
    text_color="#4A9EFF",
    justify="left"
)
title.place(x=25, y=25)


menu_title = ctk.CTkLabel(
    sidebar,
    text="MENU",
    font=("Arial", 12, "bold"),
    text_color="#777777"
)
menu_title.place(x=25, y=145)


# Main Frame
main_frame = ctk.CTkFrame(
    window,
    width=680,
    height=600,
    fg_color="#171717",
    corner_radius=0
)
main_frame.place(x=220, y=0)


# Header
welcome = ctk.CTkLabel(
    main_frame,
    text="My Tasks",
    font=("Arial", 32, "bold"),
    text_color="white"
)
welcome.place(x=35, y=35)


subtitle = ctk.CTkLabel(
    main_frame,
    text="Organize your day and stay productive.",
    font=("Arial", 15),
    text_color="#999999"
)
subtitle.place(x=38, y=85)


# New Task Button
new_task_button = ctk.CTkButton(
    main_frame,
    text="New Task +",
    width=150,
    height=45,
    corner_radius=15,
    fg_color="#2878E5",
    hover_color="#1E63C0",
    text_color="white",
    font=("Arial", 15, "bold"),
    command=lambda: TaskDialog(window, save_new_task)
)
new_task_button.place(x=480, y=40)


# Statistics Card
task_card = ctk.CTkFrame(
    main_frame,
    width=610,
    height=130,
    fg_color="#242424",
    corner_radius=20
)
task_card.place(x=35, y=145)


task_count_label = ctk.CTkLabel(
    task_card,
    text="0",
    font=("Arial", 40, "bold"),
    text_color="#4A9EFF"
)
task_count_label.place(x=30, y=25)


task_text = ctk.CTkLabel(
    task_card,
    text="Tasks Created",
    font=("Arial", 16),
    text_color="#BBBBBB"
)
task_text.place(x=35, y=80)


# Task List Title
list_title = ctk.CTkLabel(
    main_frame,
    text="Your Task List",
    font=("Arial", 22, "bold"),
    text_color="white"
)
list_title.place(x=35, y=300)


# Scrollable Task List
task_list_frame = ctk.CTkScrollableFrame(
    main_frame,
    width=590,
    height=215,
    fg_color="transparent",
    corner_radius=10
)
task_list_frame.place(x=30, y=345)


# Functions

def save_new_task(title, description, due_date):
    add_task(title, description, due_date)
    refresh_tasks()


def refresh_tasks():

    for widget in task_list_frame.winfo_children():
        widget.destroy()

    all_tasks = get_tasks()

    task_count_label.configure(
        text=str(get_task_count())
    )

    if current_filter == "Today":
        tasks = [
            task for task in all_tasks
            if task[3] == date.today().isoformat()
        ]

    elif current_filter == "Completed":
        tasks = [
            task for task in all_tasks
            if task[4] == 1
        ]

    else:
        tasks = all_tasks

    if not tasks:

        empty_text = ctk.CTkLabel(
            task_list_frame,
            text="No tasks found.",
            font=("Arial", 16),
            text_color="#777777"
        )
        empty_text.pack(pady=30)

        return

    for task in tasks:

        item = TaskItem(
            task_list_frame,
            task,
            toggle_task,
            remove_task,
            open_edit_dialog
        )

        item.pack(fill="x", padx=5, pady=7)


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


def remove_task(task_id):

    answer = messagebox.askyesno(
        "Delete Task",
        "Are you sure you want to delete this task?"
    )

    if answer:
        delete_task(task_id)
        refresh_tasks()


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


def save_edit_task(task_id, title, description, due_date):

    update_task(
        task_id,
        title,
        description,
        due_date
    )

    refresh_tasks()


def change_filter(filter_name):

    global current_filter

    current_filter = filter_name

    list_title.configure(
        text=f"{filter_name} Tasks"
    )

    refresh_tasks()


# Sidebar Buttons

today_button = ctk.CTkButton(
    sidebar,
    text="Today",
    width=175,
    height=42,
    corner_radius=12,
    fg_color="#303030",
    hover_color="#3A3A3A",
    text_color="white",
    font=("Arial", 15),
    anchor="w",
    command=lambda: change_filter("Today")
)
today_button.place(x=20, y=180)


all_button = ctk.CTkButton(
    sidebar,
    text="All Tasks",
    width=175,
    height=42,
    corner_radius=12,
    fg_color="transparent",
    hover_color="#303030",
    text_color="#BBBBBB",
    font=("Arial", 15),
    anchor="w",
    command=lambda: change_filter("All")
)
all_button.place(x=20, y=230)


completed_button = ctk.CTkButton(
    sidebar,
    text="Completed",
    width=175,
    height=42,
    corner_radius=12,
    fg_color="transparent",
    hover_color="#303030",
    text_color="#BBBBBB",
    font=("Arial", 15),
    anchor="w",
    command=lambda: change_filter("Completed")
)
completed_button.place(x=20, y=280)


# Initial Display
refresh_tasks()


# Run Application
window.mainloop()
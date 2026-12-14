import customtkinter as ctk
import jdatetime
from datetime import datetime


class TaskItem(ctk.CTkFrame):

    def __init__(
        self,
        parent,
        task,
        complete_callback,
        delete_callback,
        edit_callback
    ):
        super().__init__(
            parent,
            fg_color="#242424",
            corner_radius=15,
            height=115
        )

        self.pack_propagate(False)

        self.task = task
        self.task_id = task[0]
        self.title = task[1]
        self.description = task[2]
        self.due_date = task[3]
        self.completed = task[4]

        self.complete_callback = complete_callback
        self.delete_callback = delete_callback
        self.edit_callback = edit_callback

        # Task Title
        title_color = "#777777" if self.completed else "white"

        self.title_label = ctk.CTkLabel(
            self,
            text=self.title,
            font=("Arial", 17, "bold"),
            text_color=title_color
        )

        self.title_label.place(x=20, y=15)

        # Task Description - Centered
        self.description_label = ctk.CTkLabel(
            self,
            text=self.description or "No description",
            font=("Arial", 15),
            text_color="#CCCCCC",
            justify="center"
        )

        self.description_label = ctk.CTkLabel(
    self,
    text=self.description or "No description",
    font=("Arial", 17),
    text_color="#CCCCCC",
    anchor="w"
)
        self.description_label.place(x=20, y=45)

        # Due Date
        if self.due_date:

            due_datetime = datetime.strptime(
                self.due_date,
                "%Y-%m-%d"
            )

            jalali_date = jdatetime.date.fromgregorian(
                date=due_datetime.date()
            )

            weekdays = [
                "Monday",
                "Tuesday",
                "Wednesday",
                "Thursday",
                "Friday",
                "Saturday",
                "Sunday"
            ]

            weekday = weekdays[jalali_date.weekday()]

            due_text = (
                f"{jalali_date.strftime('%Y/%m/%d')} - {weekday}"
            )

        else:
            due_text = "No date"

        self.date_label = ctk.CTkLabel(
            self,
            text=f"Date: {due_text}",
            font=("Arial", 11),
            text_color="#4A9EFF"
        )

        self.date_label.place(x=20, y=78)

        # Completion Checkbox
        self.completion_checkbox = ctk.CTkCheckBox(
            self,
            text="",
            width=28,
            height=28,
            checkbox_width=24,
            checkbox_height=24,
            corner_radius=6,
            fg_color="#16A34A",
            hover_color="#15803D",
            border_color="#9CA3AF",
            checkmark_color="white",
            command=self.toggle_completion
        )

        self.completion_checkbox.place(
            relx=0.95,
            rely=0.5,
            anchor="center"
        )

        if self.completed:
            self.completion_checkbox.select()

        # Edit Button
        self.edit_button = ctk.CTkButton(
            self,
            text="Edit",
            width=65,
            height=30,
            corner_radius=8,
            fg_color="#444444",
            hover_color="#555555",
            font=("Arial", 11),
            command=lambda: self.edit_callback(self.task_id)
        )

        self.edit_button.place(x=175, y=78)

        # Delete Button
        self.delete_button = ctk.CTkButton(
            self,
            text="Delete",
            width=65,
            height=30,
            corner_radius=8,
            fg_color="#B83232",
            hover_color="#922525",
            font=("Arial", 11),
            command=lambda: self.delete_callback(self.task_id)
        )

        self.delete_button.place(x=248, y=78)

    # Toggle Completion
    def toggle_completion(self):

        self.complete_callback(self.task_id)
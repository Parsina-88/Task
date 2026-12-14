import customtkinter as ctk
from tkinter import messagebox
from datetime import datetime
import jdatetime


class TaskDialog(ctk.CTkToplevel):

    def __init__(self, parent, save_callback):
        super().__init__(parent)

        self.save_callback = save_callback

        self.title("Create New Task")
        self.geometry("450x480")
        self.resizable(False, False)
        self.configure(fg_color="#202020")

        self.transient(parent)
        self.grab_set()

        self.title_label = ctk.CTkLabel(
            self,
            text="Create New Task",
            font=("Arial", 25, "bold"),
            text_color="#4A9EFF"
        )
        self.title_label.pack(pady=(25, 20))

        self.task_title_label = ctk.CTkLabel(
            self,
            text="Task Title",
            font=("Arial", 14),
            text_color="white"
        )
        self.task_title_label.pack(anchor="w", padx=35)

        self.task_title_entry = ctk.CTkEntry(
            self,
            width=380,
            height=40,
            placeholder_text="Enter task title..."
        )
        self.task_title_entry.pack(pady=(5, 15))

        self.description_label = ctk.CTkLabel(
            self,
            text="Description",
            font=("Arial", 14),
            text_color="white"
        )
        self.description_label.pack(anchor="w", padx=35)

        self.description_entry = ctk.CTkTextbox(
            self,
            width=380,
            height=100
        )
        self.description_entry.pack(pady=(5, 15))

        self.date_label = ctk.CTkLabel(
            self,
            text="Date:",
            font=("Arial", 17),
            text_color="white"
        )
        self.date_label.pack(anchor="w", padx=35)

        self.date_entry = ctk.CTkEntry(
            self,
            width=380,
            height=40,
            placeholder_text="1405-09-29"
        )
        self.date_entry.pack(pady=(5, 20))

        self.save_button = ctk.CTkButton(
            self,
            text="Save Task",
            width=180,
            height=45,
            corner_radius=12,
            fg_color="#2878E5",
            hover_color="#1E63C0",
            font=("Arial", 15, "bold"),
            command=self.save_task
        )
        self.save_button.pack(pady=5)

    def save_task(self):

        title = self.task_title_entry.get().strip()

        description = self.description_entry.get(
            "1.0", "end"
        ).strip()

        due_date = self.date_entry.get().strip()

        if not title:
            messagebox.showwarning(
                "Missing Title",
                "Please enter a task title."
            )
            return

        if due_date:

            try:
                if len(due_date.split("-")[0]) == 4:
                    year = int(due_date.split("-")[0])

                    if year >= 1700:
                        parsed_date = datetime.strptime(
                            due_date, "%Y-%m-%d"
                        )
                        due_date = parsed_date.strftime("%Y-%m-%d")

                    else:
                        jalali_date = jdatetime.datetime.strptime(
                            due_date, "%Y-%m-%d"
                        )
                        due_date = jalali_date.togregorian().strftime(
                            "%Y-%m-%d"
                        )

            except ValueError:
                messagebox.showwarning(
                    "Invalid Date",
                    "Enter a valid date like 2026-12-20 or 1405-09-29."
                )
                return

        self.save_callback(
            title,
            description,
            due_date
        )

        self.destroy()
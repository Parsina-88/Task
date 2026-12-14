import customtkinter as ctk
from tkinter import messagebox


class EditDialog(ctk.CTkToplevel):

    def __init__(self, parent, task, save_callback):
        super().__init__(parent)

        self.task = task
        self.save_callback = save_callback

        self.title("Edit Task")
        self.geometry("450x480")
        self.resizable(False, False)
        self.configure(fg_color="#202020")

        self.transient(parent)
        self.grab_set()

        # Window Title
        title_label = ctk.CTkLabel(
            self,
            text="Edit Task",
            font=("Arial", 25, "bold"),
            text_color="#4A9EFF"
        )
        title_label.pack(pady=(25, 20))

        # Task Title
        ctk.CTkLabel(
            self,
            text="Task Title",
            font=("Arial", 14),
            text_color="white"
        ).pack(anchor="w", padx=35)

        self.title_entry = ctk.CTkEntry(
            self,
            width=380,
            height=40
        )
        self.title_entry.pack(pady=(5, 15))

        self.title_entry.insert(0, task[1])

        # Description
        ctk.CTkLabel(
            self,
            text="Description",
            font=("Arial", 14),
            text_color="white"
        ).pack(anchor="w", padx=35)

        self.description_entry = ctk.CTkTextbox(
            self,
            width=380,
            height=100
        )
        self.description_entry.pack(pady=(5, 15))

        self.description_entry.insert(
            "1.0",
            task[2] or ""
        )

        # Due Date
        ctk.CTkLabel(
            self,
            text="Due Date (YYYY-MM-DD)",
            font=("Arial", 14),
            text_color="white"
        ).pack(anchor="w", padx=35)

        self.date_entry = ctk.CTkEntry(
            self,
            width=380,
            height=40
        )
        self.date_entry.pack(pady=(5, 20))

        self.date_entry.insert(
            0,
            task[3] or ""
        )

        # Update Button
        update_button = ctk.CTkButton(
            self,
            text="Update Task",
            width=180,
            height=45,
            corner_radius=12,
            fg_color="#2878E5",
            hover_color="#1E63C0",
            font=("Arial", 15, "bold"),
            command=self.update_task
        )
        update_button.pack(pady=5)

    # Update Task
    def update_task(self):

        title = self.title_entry.get().strip()

        description = self.description_entry.get(
            "1.0",
            "end"
        ).strip()

        due_date = self.date_entry.get().strip()

        if not title:
            messagebox.showwarning(
                "Missing Title",
                "Please enter a task title."
            )
            return

        self.save_callback(
            self.task[0],
            title,
            description,
            due_date
        )

        self.destroy()
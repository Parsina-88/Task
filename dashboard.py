import customtkinter as ctk
from task_item import TaskItem


class Dashboard(ctk.CTkFrame):

    def __init__(
        self,
        parent,
        new_task_callback,
        filter_callback,
        complete_callback,
        delete_callback,
        edit_callback
    ):
        super().__init__(
            parent,
            fg_color="#161616",
            corner_radius=0
        )

        self.pack(fill="both", expand=True)

        self.new_task_callback = new_task_callback
        self.filter_callback = filter_callback

        self.complete_callback = complete_callback
        self.delete_callback = delete_callback
        self.edit_callback = edit_callback

        self.create_sidebar()
        self.create_main_area()

    # SIDEBAR
    def create_sidebar(self):

        self.sidebar = ctk.CTkFrame(
            self,
            width=210,
            fg_color="#1D1D1D",
            corner_radius=0
        )

        self.sidebar.pack(
            side="left",
            fill="y"
        )

        self.sidebar.pack_propagate(False)

        ctk.CTkLabel(
            self.sidebar,
            text="PARSINA\nTASKS",
            font=("Arial", 25, "bold"),
            text_color="#60A5FA",
            justify="left"
        ).pack(anchor="w", padx=25, pady=(35, 55))

        ctk.CTkLabel(
            self.sidebar,
            text="WORKSPACE",
            font=("Arial", 11, "bold"),
            text_color="#64748B"
        ).pack(anchor="w", padx=25, pady=(0, 15))

        self.create_menu_button("Today", "Today")
        self.create_menu_button("All Tasks", "All")
        self.create_menu_button("Completed", "Completed")

        ctk.CTkLabel(
            self.sidebar,
            text="PRODUCTIVITY",
            font=("Arial", 11, "bold"),
            text_color="#64748B"
        ).pack(anchor="w", padx=25, pady=(45, 15))

        ctk.CTkLabel(
            self.sidebar,
            text="Stay focused.\nGet things done.",
            font=("Arial", 13),
            text_color="#94A3B8",
            justify="left"
        ).pack(anchor="w", padx=25)

    # MENU BUTTONS
    def create_menu_button(self, text, filter_name):

        button = ctk.CTkButton(
            self.sidebar,
            text=text,
            width=175,
            height=42,
            corner_radius=10,
            fg_color="transparent",
            hover_color="#263750",
            text_color="#CBD5E1",
            font=("Arial", 14),
            anchor="w",
            command=lambda: self.filter_callback(filter_name)
        )

        button.pack(padx=17, pady=5)

    # MAIN AREA
    def create_main_area(self):

        self.main_area = ctk.CTkFrame(
            self,
            fg_color="#161616",
            corner_radius=0
        )

        self.main_area.pack(
            side="left",
            fill="both",
            expand=True,
            padx=30,
            pady=25
        )

        # HEADER

        header = ctk.CTkFrame(
            self.main_area,
            fg_color="transparent"
        )

        header.pack(fill="x")

        header_left = ctk.CTkFrame(
            header,
            fg_color="transparent"
        )

        header_left.pack(side="left")

        ctk.CTkLabel(
            header_left,
            text="My Dashboard",
            font=("Arial", 29, "bold"),
            text_color="white"
        ).pack(anchor="w")

        ctk.CTkLabel(
            header_left,
            text="Manage your tasks and stay productive.",
            font=("Arial", 13),
            text_color="#94A3B8"
        ).pack(anchor="w", pady=(5, 0))

        ctk.CTkButton(
            header,
            text="+ New Task",
            width=135,
            height=42,
            corner_radius=10,
            fg_color="#2563EB",
            hover_color="#1D4ED8",
            font=("Arial", 13, "bold"),
            command=self.new_task_callback
        ).pack(side="right", pady=8)

        # STATISTICS

        stats_frame = ctk.CTkFrame(
            self.main_area,
            fg_color="transparent"
        )

        stats_frame.pack(fill="x", pady=(30, 20))

        self.total_value = self.create_stat_card(
            stats_frame,
            "TOTAL TASKS",
            "0",
            "#60A5FA"
        )

        self.completed_value = self.create_stat_card(
            stats_frame,
            "COMPLETED",
            "0",
            "#34D399"
        )

        self.pending_value = self.create_stat_card(
            stats_frame,
            "PENDING",
            "0",
            "#FBBF24"
        )

        # PROGRESS SECTION

        progress_card = ctk.CTkFrame(
            self.main_area,
            fg_color="#1E293B",
            corner_radius=15
        )

        progress_card.pack(fill="x", pady=(0, 22))

        progress_header = ctk.CTkFrame(
            progress_card,
            fg_color="transparent"
        )

        progress_header.pack(
            fill="x",
            padx=18,
            pady=(15, 8)
        )

        ctk.CTkLabel(
            progress_header,
            text="Overall Progress",
            font=("Arial", 14, "bold"),
            text_color="white"
        ).pack(side="left")

        self.progress_label = ctk.CTkLabel(
            progress_header,
            text="0%",
            font=("Arial", 14, "bold"),
            text_color="#60A5FA"
        )

        self.progress_label.pack(side="right")

        self.progress_bar = ctk.CTkProgressBar(
            progress_card,
            height=10,
            corner_radius=10,
            progress_color="#3B82F6",
            fg_color="#334155"
        )

        self.progress_bar.pack(
            fill="x",
            padx=18,
            pady=(0, 17)
        )

        self.progress_bar.set(0)

        # TASK LIST HEADER

        list_header = ctk.CTkFrame(
            self.main_area,
            fg_color="transparent"
        )

        list_header.pack(fill="x", pady=(0, 12))

        self.list_title = ctk.CTkLabel(
            list_header,
            text="Your Tasks",
            font=("Arial", 20, "bold"),
            text_color="white"
        )

        self.list_title.pack(side="left")

        # TASK LIST

        self.task_list_frame = ctk.CTkScrollableFrame(
            self.main_area,
            fg_color="transparent",
            corner_radius=10
        )

        self.task_list_frame.pack(
            fill="both",
            expand=True
        )

    # STATISTICS CARD
    def create_stat_card(self, parent, title, value, color):

        card = ctk.CTkFrame(
            parent,
            width=190,
            height=95,
            fg_color="#1E293B",
            corner_radius=15
        )

        card.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(0, 10)
        )

        card.pack_propagate(False)

        ctk.CTkLabel(
            card,
            text=title,
            font=("Arial", 10, "bold"),
            text_color="#94A3B8"
        ).pack(anchor="w", padx=15, pady=(14, 5))

        value_label = ctk.CTkLabel(
            card,
            text=value,
            font=("Arial", 27, "bold"),
            text_color=color
        )

        value_label.pack(anchor="w", padx=15)

        return value_label

    # UPDATE DASHBOARD
    def update_dashboard(self, tasks, all_tasks):

        for widget in self.task_list_frame.winfo_children():
            widget.destroy()

        total = len(all_tasks)

        completed = sum(
            1 for task in all_tasks if task[4] == 1
        )

        pending = total - completed

        percentage = (
            int((completed / total) * 100)
            if total > 0 else 0
        )

        self.total_value.configure(text=str(total))

        self.completed_value.configure(
            text=str(completed)
        )

        self.pending_value.configure(
            text=str(pending)
        )

        self.progress_label.configure(
            text=f"{percentage}%"
        )

        self.progress_bar.set(
            percentage / 100
        )

        if not tasks:

            ctk.CTkLabel(
                self.task_list_frame,
                text="No tasks yet. Create your first task!",
                font=("Arial", 15),
                text_color="#64748B"
            ).pack(pady=30)

            return

        for task in tasks:

            item = TaskItem(
                self.task_list_frame,
                task,
                self.complete_callback,
                self.delete_callback,
                self.edit_callback
            )

            item.pack(
                fill="x",
                padx=5,
                pady=7
            )

    # CHANGE LIST TITLE
    def update_filter_title(self, filter_name):

        if filter_name == "All":
            title = "All Tasks"

        elif filter_name == "Today":
            title = "Today's Tasks"

        else:
            title = "Completed Tasks"

        self.list_title.configure(text=title)
import tkinter as tk
from datetime import date
from tkinter import messagebox, ttk
from constants import appheight, appwidth, bgcolor, fonts, textcolour1
from database import categories
from dock import bottomDock
from widgets import Page, RoundButton, RoundRectangle


SELECT_CATEGORY = "(Select a Category)"


class NewSubPage(Page):
    def __init__(self, master):
        self.master = master
        self.frame = tk.Frame(self.master, width=appwidth, height=appheight, bg="#000000")
        self.save_command = None

        self.background = tk.Canvas(
            self.frame,
            width=appwidth,
            height=appheight,
            highlightthickness=0,
            bg="#000000",
        )
        self.background.place(x=0, y=0)
        RoundRectangle(
            self.background,
            0,
            78,
            appwidth,
            appheight + 60,
            radius=40,
            fill=bgcolor,
            outline="",
        )

        self.header = tk.Label(
            self.frame,
            text="Subscription Tracker",
            font=fonts["h2"],
            fg=bgcolor,
            bg="#000000",
        )
        self.header.place(x=appwidth // 2, y=39, anchor="center")

        self.heading = tk.Label(
            self.frame,
            text="New subscription",
            font=fonts["h1"],
            fg=textcolour1,
            bg=bgcolor,
        )
        self.heading.place(x=24, y=99)

        self.description = tk.Label(
            self.frame,
            text="Add a recurring payment to your tracker.",
            font=fonts["smalltext"],
            fg="#777777",
            bg=bgcolor,
        )
        self.description.place(x=26, y=145)

        self.name_entry = self._entry_field("Name", 24, 184, 345)
        self.cost_entry = self._entry_field("Cost ($)", 24, 286, 164)

        tk.Label(
            self.frame,
            text="Billing cycle",
            font=fonts["text"],
            fg=textcolour1,
            bg=bgcolor,
        ).place(x=205, y=286)
        self.repetition = ttk.Combobox(
            self.frame,
            values=("Weekly", "Monthly", "Yearly"),
            state="readonly",
            font=fonts["text"],
        )
        self.repetition.set("Monthly")
        self.repetition.place(x=205, y=316, width=164, height=48)

        tk.Label(
            self.frame,
            text="Category",
            font=fonts["text"],
            fg=textcolour1,
            bg=bgcolor,
        ).place(x=24, y=388)
        self.category = ttk.Combobox(
            self.frame,
            values=(SELECT_CATEGORY, *categories),
            state="readonly",
            font=fonts["text"],
        )
        self.category.set(SELECT_CATEGORY)
        self.category.place(x=24, y=418, width=345, height=48)

        self.start_date_entry = self._entry_field("Start date (YYYY-MM-DD)", 24, 490, 164)
        self.start_date_entry.insert(0, date.today().isoformat())
        self.end_date_entry = self._entry_field("End date (optional)", 205, 490, 164)

        self.date_hint = tk.Label(
            self.frame,
            text="Leave the end date blank for an ongoing subscription.",
            font=fonts["smalltext"],
            fg="#777777",
            bg=bgcolor,
        )
        self.date_hint.place(x=26, y=569)

        self.save_button = RoundButton(
            self.frame,
            "Add subscription",
            width=345,
            height=56,
            x=24,
            y=630,
            bg="#000000",
            fg="#FFFFFF",
            hovercolor="#333333",
            radius=16,
        )
        self.save_button.set_command(self.save)

        self.dock = bottomDock(self.frame, active="add")

    def _entry_field(self, label, x, y, width):
        tk.Label(
            self.frame,
            text=label,
            font=fonts["text"],
            fg=textcolour1,
            bg=bgcolor,
        ).place(x=x, y=y)
        entry = tk.Entry(
            self.frame,
            font=fonts["text"],
            relief="flat",
            bd=0,
            highlightthickness=1,
            highlightbackground="#D5D5D5",
            highlightcolor="#000000",
            bg="#FFFFFF",
            fg=textcolour1,
            insertbackground=textcolour1,
        )
        entry.place(x=x, y=y + 30, width=width, height=48)
        return entry

    def set_save_command(self, command):
        self.save_command = command

    def reset_fields(self):
        self.name_entry.delete(0, tk.END)
        self.cost_entry.delete(0, tk.END)
        self.start_date_entry.delete(0, tk.END)
        self.start_date_entry.insert(0, date.today().isoformat())
        self.end_date_entry.delete(0, tk.END)
        self.category.set(SELECT_CATEGORY)
        self.repetition.set("Monthly")

    def save(self):
        name = self.name_entry.get()
        if not name:
            messagebox.showerror("Missing name", "Enter a name for the subscription.")
            self.name_entry.focus_set()
            return

        try:
            cost = float(self.cost_entry.get())
        except ValueError:
            messagebox.showerror("Invalid cost", "Enter a numeric cost.")
            self.cost_entry.focus_set()
            return

        start_date = self.start_date_entry.get()
        end_date = self.end_date_entry.get() or None
        repetitions = {"Weekly": 7, "Monthly": 30, "Yearly": 365}
        try:
            added = self.save_command(
                name,
                cost,
                self.category.get(),
                repetitions[self.repetition.get()],
                start_date,
                end_date,
            )
        except ValueError as error:
            messagebox.showerror("Invalid subscription", str(error))
            return

        if added:
            self.reset_fields()
            return

        messagebox.showerror(
            "Name already exists",
            "A subscription with this name already exists. Choose a different name.",
        )

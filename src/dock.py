import tkinter as tk
from PIL import Image, ImageTk
from constants import fonts, appwidth, appheight, cardcolor
from widgets import *

dockheight = 80

class bottomDock:
    def __init__(self, master, active="manage"):
        self.master = master
        self.dashboard_command = None
        self.add_command = None
        self.manage_command = None

        self.canvas = tk.Canvas(self.master, width=appwidth, height=dockheight, highlightthickness=0, bg="#000000")
        self.canvas.place(x=0, y=appheight - dockheight)

        # selected and unselected states
        dashcolor = "#333333"
        managecolor = "#333333"
        if active == "dashboard":
            dashcolor = cardcolor
        elif active == "manage":
            managecolor = cardcolor

        dash_img = Image.open("assets/icons/dashboard.png")
        self.dash_img = ImageTk.PhotoImage(dash_img)
        self.canvas.create_image(98, 40, image=self.dash_img, tag="dashboard")

        manage_img = Image.open("assets/icons/manage.png")
        self.manage_img = ImageTk.PhotoImage(manage_img)
        self.canvas.create_image(295, 40, image=self.manage_img, tag="manage")

        middle = appwidth / 2
        self.canvas.create_oval(middle - 27, 13, middle + 27, 67, fill=cardcolor, outline="", tag="add")
        self.canvas.create_text(middle, 37, text="+", font=("Segoe UI", -40), fill="#000000", tag="add")

        self.canvas.tag_bind("dashboard", "<Button-1>", self.handle_dashboard)
        self.canvas.tag_bind("add", "<Button-1>", self.handle_add)
        self.canvas.tag_bind("manage", "<Button-1>", self.handle_manage)

    def set_dashboard_command(self, command):
        self.dashboard_command = command

    def set_add_command(self, command):
        self.add_command = command

    def set_manage_command(self, command):
        self.manage_command = command

    def handle_dashboard(self, event=None):
        if self.dashboard_command:
            self.dashboard_command()

    def handle_add(self, event=None):
        if self.add_command:
            self.add_command()

    def handle_manage(self, event=None):
        if self.manage_command:
            self.manage_command()

# just for testing 
if __name__ == "__main__":
    from constants import load_fonts
    root = tk.Tk()
    root.geometry(f"{appwidth}x{appheight}")
    load_fonts()

    def hello():
        print("clicked")

    dock = bottomDock(root, active="manage")
    dock.set_dashboard_command(hello)
    dock.set_add_command(hello)
    dock.set_manage_command(hello)
    root.mainloop()
import tkinter as tk
from constants import fonts, textcolour1, appwidth, appheight


class LoginPage:
    def __init__(self, master):
        self.master = master
        self.frame = tk.Frame(self.master, bg="lightpink", width=appwidth, height=appheight)
        
    def show(self):
        self.frame.place(x=0, y=0)
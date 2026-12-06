import tkinter as tk
from constants import fonts, textcolour1, appwidth, appheight, bgcolor
from widgets import *

class SimpleGraphPage(Page):
    def __init__(self, master, type):
        """
        Type is either login or register
        """
        self.master = master
        self.frame = tk.Frame(self.master, width=appwidth, height=appheight, bg=bgcolor)

        pass
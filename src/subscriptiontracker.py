import tkinter as tk
from model import *
from controller import *
from view import *

class SubscriptionTracker:
    def __init__(self, master):
        self.view = View(master)
        self.model = Model()
        self.controller = Controller(self.model, self.view)


if __name__ == "__main__":
    root = tk.Tk()
    my_gui = SubscriptionTracker(root)
    root.mainloop()
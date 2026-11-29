import tkinter as tk
from model import *
from controller import *
from view import *

class SubscriptionTracker:
    def __init__(self, master):
        view = View(master)
        model = Model()
        controller = Controller(model, view)


if __name__ == "__main__":
    root = tk.Tk()
    my_gui = SubscriptionTracker(root)
    root.mainloop()
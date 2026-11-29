import tkinter as tk
from constants import fonts, textcolour1, appwidth, appheight
from PIL import Image, ImageTk


class LoginPage:
    def __init__(self, master):
        self.master = master
        self.frame = tk.Frame(self.master, width=appwidth, height=appheight)

        self.label = tk.Label(self.frame, text="Let’s sign you in.", font=fonts["h1"], fg="#000000")
        self.label.place(x=24, y=94)

        backarrow_img = Image.open("assets/icons/back.png")
        backarrow_img = backarrow_img.resize((24, 24), Image.LANCZOS)
        backarrow_img = backarrow_img.transpose(Image.FLIP_LEFT_RIGHT)
        self.back_img = ImageTk.PhotoImage(backarrow_img)

        self.backarrow = tk.Label(self.frame, image=self.backarrow_img)
        self.backarrow.place(x=24, y=48)
        
    def show(self):
        self.frame.place(x=0, y=0)


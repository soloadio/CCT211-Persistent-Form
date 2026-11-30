import tkinter as tk
from constants import fonts, textcolour1, appwidth, appheight
from PIL import Image, ImageTk
from widgets import *


class RegisterPage:
    def __init__(self, master):
        self.master = master
        self.frame = tk.Frame(self.master, width=appwidth, height=appheight)

        self.title = tk.Label(self.frame, text="Let’s get started!", font=fonts["h1"], fg="#000000")
        self.title.place(x=24, y=94)

        backarrow_img = Image.open("assets/icons/backarrow.png")
        backarrow_img = backarrow_img.resize((24, 24), Image.LANCZOS)
        backarrow_img = backarrow_img.transpose(Image.FLIP_LEFT_RIGHT)
        self.backarrow_img = ImageTk.PhotoImage(backarrow_img)

        self.backarrow = tk.Label(self.frame, image=self.backarrow_img)
        self.backarrow.place(x=24, y=48)

        self.subtitle = tk.Label(self.frame, text="Welcome to\nSubscription Tracker!", font=fonts["h2"], fg="#D5D5D5", justify="left")
        self.subtitle.place(x=24, y=175)

        self.fullname = SimpleForm(self.frame, "Full Name", x=24, y=341)
        self.username = SimpleForm(self.frame, "Username", x=24, y=448)
        self.password = SimpleForm(self.frame, "Password", x=24, y=555, icon="assets/icons/showeye.png", password=True)


        self.register = RoundButton(self.frame, "Register", x=24, y=726)

        self.label1 = tk.Label(self.frame, text="Already have an account?", font=fonts["smalltext"], fg="#D5D5D5")
        self.label1.place(x=102, y=704)
        self.loginlabel = tk.Label(self.frame, text="Login", font=fonts["smalltext"], fg="#000000")
        self.loginlabel.place(x=237, y=704)
        
    def show(self):
        self.frame.place(x=0, y=0)

    def hide(self):
        self.frame.place_forget()
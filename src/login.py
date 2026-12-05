import tkinter as tk
from constants import fonts, textcolour1, appwidth, appheight, bgcolor
from PIL import Image, ImageTk
from widgets import *
from tkinter import messagebox


class EntryPage:
    def __init__(self, master, type):
        """
        Type is either login or register
        """
        self.master = master
        self.frame = tk.Frame(self.master, width=appwidth, height=appheight, bg=bgcolor)
        self.type = type

        texth1 = ""
        if type == "login":
            texth1 = "Let’s sign you in."
        else:
            texth1 = "Let’s get started!"

        self.title = tk.Label(self.frame, text=texth1, font=fonts["h1"], fg="#000000", bg=bgcolor)
        self.title.place(x=24, y=94)

        backarrow_img = Image.open("assets/icons/backarrow.png")
        backarrow_img = backarrow_img.resize((24, 24), Image.LANCZOS)
        backarrow_img = backarrow_img.transpose(Image.FLIP_LEFT_RIGHT)
        self.backarrow_img = ImageTk.PhotoImage(backarrow_img)

        self.backarrow = tk.Label(self.frame, image=self.backarrow_img, bg=bgcolor)
        self.backarrow.place(x=24, y=48)

        
        texth2 = ""
        if type == "login":
            texth2 = "Welcome back\nYou’ve been missed!"
        else:
            texth2 = "Welcome to\nSubscription Tracker!"
        
        self.subtitle = tk.Label(self.frame, text=texth2, font=fonts["h2"], fg="#D5D5D5", justify="left", bg=bgcolor)
        self.subtitle.place(x=24, y=175)

        self.username = SimpleForm(self.frame, "Username", x=24, y=341)
        self.password = SimpleForm(self.frame, "Password", x=24, y=448, icon="assets/icons/showeye.png", password=True)


        self.login = RoundButton(self.frame, "Login", x=24, y=726)

        textlabel1 = ""
        textregisterlabel = ""
        if type == "login":
            textlabel1 = "Don’t have an account?"
            textregisterlabel = "Register"
        else:
            textlabel1 = "Already have an account?"
            textregisterlabel = "Login"

        self.label1 = tk.Label(self.frame, text=textlabel1, font=fonts["smalltext"], fg="#D5D5D5", bg=bgcolor)
        self.label1.place(x=102, y=704)
        self.registerlabel = tk.Label(self.frame, text=textregisterlabel, font=fonts["smalltext"], fg="#000000", bg=bgcolor)
        self.registerlabel.place(x=237, y=704)

    def show_error(self):
        messagebox.showerror(f"{self.type.capatalize()} Failed", "Invalid username or password.")

    def show(self):
        self.frame.place(x=0, y=0)

    def hide(self):
        self.frame.place_forget()

class LoginPage(EntryPage):
    def __init__(self, master):
        super().__init__(master, "login")

class RegisterPage(EntryPage):
    def __init__(self, master):
        super().__init__(master, "register")
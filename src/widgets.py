import tkinter as tk
from constants import fonts, textcolour1, appwidth, appheight
from PIL import Image, ImageTk


class SimpleForm:
    def __init__(self, master, labeltext, width=345, height=61, x=0, y=0, icon=None, password=False):
        self.master = master
        self.frame = tk.Frame(self.master)
        self.formlabel = tk.Label(self.frame, text=labeltext, font=fonts["text"], fg="#000000")
        self.formlabel.pack(anchor="w")

        self.box = tk.Canvas(self.frame, width=345, height=61, highlightthickness=0)
        self.box.pack()
        self.round_rectangle = RoundRectangle(self.box, 1, 1, 344, 60, radius=16, outline="#000000", width=1)

        input = tk.StringVar()
        self.entry = tk.Entry(self.box, textvariable=input, font=fonts["text"], highlightthickness=0, bd=0, relief="flat", bg=self.box["bg"])

        self.placeholder = "Enter " + labeltext
        self.password = password
        self.entry.bind("<FocusIn>", self.remove_placeholder)
        self.entry.bind("<FocusOut>", self.show_placeholder)
        self.show_placeholder()

        right_padding = 16
        if icon:
            right_padding = 48

        self.box.create_window(16, height//2, window=self.entry, anchor="w", width=width-16-right_padding)

        self.frame.place(x=x, y=y)

        if icon:
            icon_img = icon
            icon_img = Image.open(icon_img)
            icon_img = icon_img.resize((24, 24), Image.LANCZOS)
            self.icon_img = ImageTk.PhotoImage(icon_img)

            self.icon = self.box.create_image(width - 16, height // 2, image=self.icon_img, anchor="e")

    def show_placeholder(self, event=None):
        if self.entry.get() == "":
            self.entry.config(fg="#D5D5D5", show="")
            self.entry.insert(0, self.placeholder)
            self.placeholdercheck = True

    def remove_placeholder(self, event=None):
        if self.placeholdercheck:
            self.entry.delete(0, "end")
            if self.password:
                self.entry.config(fg="#000000", show="•")
            else:
                self.entry.config(show="")
            self.placeholdercheck = False

    def get(self):
        if self.placeholdercheck == True:
            return ""

        else:
            return self.entry.get()

class RoundRectangle:
    def __init__(self, canvas, x1, y1, x2, y2, radius=25, **kwargs):
        """
        Method taken from: https://stackoverflow.com/questions/44099594/how-to-make-a-tkinter-canvas-rectangle-with-rounded-corners
        """
        
        points = [x1+radius, y1,
                x1+radius, y1,
                x2-radius, y1,
                x2-radius, y1,
                x2, y1,
                x2, y1+radius,
                x2, y1+radius,
                x2, y2-radius,
                x2, y2-radius,
                x2, y2,
                x2-radius, y2,
                x2-radius, y2,
                x1+radius, y2,
                x1+radius, y2,
                x1, y2,
                x1, y2-radius,
                x1, y2-radius,
                x1, y1+radius,
                x1, y1+radius,
                x1, y1]

        self.roundrectangle = canvas.create_polygon(points, **kwargs, smooth=True)


class RoundButton:
    def __init__(self, master, text, width=345, height=61, x=0, y=0, bg="#000000", fg="#FFFFFF", hovercolor="#333333", radius=16):
        self.canvas = tk.Canvas(master, width=width, height=height, highlightthickness=0)
        self.rect = RoundRectangle(self.canvas, 0, 0, width, height, radius=radius, fill=bg, outline="")
        self.canvas.create_text(width // 2, height // 2, text=text, font=fonts["text"], fill=fg)
        self.canvas.place(x=x, y=y)

        self.canvas.bind("<Enter>", lambda x: self.canvas.itemconfig(self.rect.roundrectangle, fill=hovercolor))
        self.canvas.bind("<Leave>", lambda x: self.canvas.itemconfig(self.rect.roundrectangle, fill=bg))

    def set_command(self, command):
        self.canvas.bind("<Button-1>", lambda x: command())

class UpcomingCharge:
    def __init__(self, master, x, y, name, subtitle, price):
        self.canvas = tk.Canvas(master, width=362, height=69,bg=master["bg"], highlightthickness=0)
        self.canvas.place(x=x, y=y)

        RoundRectangle(self.canvas, 0, 0, 362, 69,radius=18, fill="#C0C0C0", outline="")
        RoundRectangle(self.canvas, 10, 9, 61, 60,radius=12, fill="#DDDDDD", outline="")
        
        self.canvas.create_text(66, 18, text=name,font=fonts["smalltext"],fill=textcolour1, anchor="nw")
        self.canvas.create_text(66, 36, text=subtitle,font=("Arial", 9),fill="#666666", anchor="nw")
        self.canvas.create_text(345, 29, text=price,font=fonts["smalltext"],fill=textcolour1, anchor="e")
import tkinter as tk
from PIL import Image, ImageTk
from constants import appwidth, appheight, fonts
from newsub import NewSubPage
from widgets import RoundButton

class EditSubPage(NewSubPage):
    # inherits NewSubPage class
    # would allow the user to edit their subscription. The name is locked (user has to make a new one to change name)
    def __init__(self, master):
        super().__init__(master)
        self.back_command = None
        self.heading.config(text="Edit Subscription")

        self.save_button.canvas.destroy()
        self.save_button = RoundButton(self.frame, "Save Changes", width=345, height=56, x=24, y=630, bg="#000000", fg="#FFFFFF", radius=16)
        self.save_button.set_command(self.save)

        # back button implementation same as login basically
        backarrow_img = Image.open("assets/icons/backarrow.png")
        backarrow_img = backarrow_img.resize((24, 24), Image.LANCZOS)
        backarrow_img = backarrow_img.transpose(Image.FLIP_LEFT_RIGHT)
        self.backarrow_img = ImageTk.PhotoImage(backarrow_img)

        self.backbutton = tk.Canvas(self.frame, width=40, height=40, highlightthickness=0, bg="#000000")
        self.backbutton.create_oval(0, 0, 39, 39, fill="#FFFFFF", outline="")
        self.backbutton.create_image(20, 20, image=self.backarrow_img)
        self.backbutton.place(x=24, y=39, anchor="w")
        self.backbutton.bind("<Button-1>", self.handle_back)

        self.dock.canvas.place_forget() # no need for dock when there is back button (might be more confusing for user if there is dock)

    def set_back_command(self, command):
        self.back_command = command

    def handle_back(self, event=None):
        if self.back_command:
            self.back_command()

    def load(self, name, data):
        self.description.config(text=f"Change the details of the {name} subscription")

        self.name_entry.config(state="normal")
        self.reset_fields()
        # namebox would be locked
        self.name_entry.insert(0, name)
        self.name_entry.config(state="readonly")
        self.cost_entry.insert(0, f"{data['cost']:.2f}")
        self.category.set(data["category"])

        if data["repetition"] == 7:
            self.repetition.set("Weekly")
        elif data["repetition"] == 365:
            self.repetition.set("Yearly")
        else:
            self.repetition.set("Monthly")

        self.start_date_entry.delete(0, tk.END)
        self.start_date_entry.insert(0, data["start_date"].isoformat())
        if data["end_date"] is not None:
            self.end_date_entry.insert(0, data["end_date"].isoformat())

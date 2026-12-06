import tkinter as tk
from tkinter.messagebox import askyesno
from constants import fonts, appwidth, appheight, bgcolor, cardcolor, iconcategories
from widgets import *
from dock import bottomDock, dockheight

# our figma wireframes numbers
topheight = 78
margin = 24
cardheight = 83
cardgap = 16
sorttop = 102
sortwidth = 68
sortheight = 38
listtop = sorttop + sortheight + 30
listheight = appheight - dockheight - listtop 

class ManagePage(Page):
    def __init__(self, master):
        self.master = master
        self.frame = tk.Frame(self.master, width=appwidth, height=appheight, bg="#000000")

        self.subscriptions = {}
        self.cards = []
        self.sortmode = "Name"
        self.selected = None
        self.edit_command = None
        self.delete_command = None

        self.background = tk.Canvas(self.frame, width=appwidth, height=appheight, highlightthickness=0, bg="#000000")
        self.background.place(x=0, y=0)
        self.panel = RoundRectangle(self.background, 0, topheight, appwidth, appheight + 60, radius=40, fill=bgcolor, outline="")

        self.title = tk.Label(self.frame, text="Subscription Tracker", font=fonts["h2"], fg=bgcolor, bg="#000000")
        self.title.place(x=appwidth // 2, y=topheight // 2, anchor="center")

        self.heading = tk.Label(self.frame, text="Manage", font=fonts["h1"], fg="#000000", bg=bgcolor)
        self.heading.place(x=margin, y=sorttop + sortheight // 2, anchor="w")
        
        # sort button functionality
        self.sortbutton = RoundButton(self.frame, "sort", width=sortwidth, height=sortheight, x=appwidth - margin - sortwidth, y=sorttop, bg=cardcolor, fg="#000000", radius=16)
        self.sortbutton.canvas.bind("<Button-1>", self.show_sort_menu)

        self.sortmenu = tk.Menu(self.frame, tearoff=0)
        self.sortmenu.add_command(label="Name", command=lambda:self.sort_by("Name"))
        self.sortmenu.add_command(label="Cost", command=lambda:self.sort_by("Cost"))
        self.sortmenu.add_command(label="Category", command=lambda:self.sort_by("category"))

        # three dots button functionalty
        self.moremenu = tk.Menu(self.frame, tearoff=0)
        self.moremenu.add_command(label="Edit", command=self.handle_edit)
        self.moremenu.add_command(label="Delete", command=self.handle_delete)

        # scroll area (source: TkDocs, course textbook ch. 9 "scrolling canvases")
        self.list = tk.Canvas(self.frame, width=appwidth, height=listheight, highlightthickness=0, bg=bgcolor, yscrollincrement=10) #increment for slowing down scroll speed
        self.list.place(x=0, y=listtop)
        self.cardframe = tk.Frame(self.list, bg=bgcolor)
        self.list.create_window(0, 0, window=self.cardframe, anchor="nw", width=appwidth)
        self.frame.bind_all("<MouseWheel>", self.scroll) # so that the whole area lets you scroll 

        self.emptylabel = tk.Label(self.cardframe, text="No subscriptions added yet", font=fonts["text"], fg="#999999", bg=bgcolor)

        self.dock = bottomDock(self.frame, active="manage")

    def set_edit_command(self, command):
        self.edit_command = command

    def set_delete_command(self, command):
        self.delete_command = command

    def load(self, subscriptions):
        self.subscriptions = subscriptions
        self.draw_cards()

    def sort_by(self, mode):
        self.sortmode = mode
        self.draw_cards()

    def price_text(self, cost, repitetion): # days between payments is reptition
        if repitetion == 30:
            return f"${cost:.2f}/mo"
        elif repitetion == 365:
            return f"${cost:.2f}/yr"
        elif repitetion == 7:
            return f"${cost:.2f}/wk"
        else:
            return f"${cost:.2f}/{repitetion}d"

    def draw_cards(self):
        for card in self.cards: #throw the older cards when sorting
            card.frame.destroy()
        self.cards = []
        self.emptylabel.pack_forget()

        duos = [] #(sort value, name) pairs so python sorts the pairs by first value
        for name in self.subscriptions:
            data = self.subscriptions[name]
            if self.sortmode == "Name":
                duos.append((name.lower(), name))
            elif self.sortmode == "Cost":
                duos.append((-data["cost"] / data["repetition"], name))
            else:
                duos.append((data["category"], name))
        duos.sort()

        if len(duos) == 0:
            self.emptylabel.pack(pady=40)

        for duo in duos:
            name = duo[1]
            data = self.subscriptions[name]
            icon = iconcategories["Others"]
            if data["category"] in iconcategories:
                icon = iconcategories[data["category"]]

            card = SubscriptionCard(self.cardframe, name, data["category"], self.price_text(data["cost"], data["repetition"]), icon)
            card.set_more_command(self.show_more_menu)
            card.frame.pack(pady=(0, cardgap))
            self.cards.append(card)

        self.list.config(scrollregion=(0, 0, appwidth, max(len(duos) * (cardheight + cardgap), listheight)))
        self.list.yview_moveto(0)

    def scroll(self, event):
        if event.delta > 0:
            self.list.yview_scroll(-1, "units")
        else:
            self.list.yview_scroll(1, "units")

    def show_sort_menu(self, event):
        self.sortmenu.tk_popup(event.x_root, event.y_root)

    def show_more_menu(self, name, event):
        self.selected = name
        self.moremenu.tk_popup(event.x_root, event.y_root)

    def handle_edit(self):
        if self.edit_command:
            self.edit_command(self.selected)

    def handle_delete(self):
        answer = askyesno("Delete Subscription", "You sure you wanna delete " + self.selected + "?")
        if answer and self.delete_command:
            self.delete_command(self.selected)

if __name__ == "__main__":  
    from constants import load_fonts

    root = tk.Tk()
    root.geometry(f"{appwidth}x{appheight}")
    load_fonts()

    sample = {
        "Spotify": {"cost": 9.99, "category": "Streaming & Entertainment", "repetition": 30},
        "Amazon Prime": {"cost": 139.00, "category": "Shopping", "repetition": 365},
        "Netflix": {"cost": 15.99, "category": "Streaming & Entertainment", "repetition": 30},
        "iCloud": {"cost": 2.99, "category": "Cloud & Security", "repetition": 30},
        "Gym": {"cost": 29.99, "category": "Health", "repetition": 30},
        "Duolingo": {"cost": 83.99, "category": "Education", "repetition": 365},
        "Microsoft 365 Family": {"cost": 10.00, "category": "Software & Productivity", "repetition": 30},
    }

    def delete(name):
        print("deleting", name)
        del sample[name]
        page.load(sample)

    def edit(name):
        print("edit", name)

    def hello():
        print("clicked")

    page = ManagePage(root)
    page.set_delete_command(delete)
    page.set_edit_command(edit)
    page.dock.set_dashboard_command(hello)
    page.dock.set_add_command(hello)
    page.dock.set_manage_command(hello)
    page.load(sample)
    page.show()
    root.mainloop()

import tkinter as tk
from constants import fonts, textcolour1, appwidth, appheight, load_fonts, bgcolor, cardcolor
from widgets import RoundRectangle, UpcomingCharge
from dock import bottomDock

class DashboardPage:
    def __init__(self, master, expenses, yearly_expense, total_spending, upcoming):
        self.master = master
        self.frame = tk.Frame(self.master, width=appwidth, height=appheight, bg=bgcolor)

        self.background = tk.Canvas(self.frame, width=appwidth, height=appheight, highlightthickness=0, bg="#000000")
        self.background.place(x=0, y=0)
        self.panel = RoundRectangle(self.background, 0, 78, appwidth, appheight + 60, radius=40, fill=bgcolor, outline="")

        # Application header (black area with white text on top like the wireframes)
        self.header = tk.Label(self.frame, text="Subscription Tracker",font=fonts["text"], fg="#FFFFFF", bg="#000000")
        self.header.place(x=100, y=22, width=193, height=36)

        self.title = tk.Label(self.frame, text="Dashboard", font=fonts["h1"], fg=textcolour1, bg=bgcolor)
        self.title.place(x=26, y=86)

        # Monthly Expense Chart
        self.monthlychart = tk.Canvas(self.frame,width=361,height=164,bg=bgcolor,highlightthickness=0)
        self.monthlychart.place(x=16, y=154)
        RoundRectangle(self.monthlychart, 0, 0, 361, 164, radius=24, fill="#FFFFFF", outline="")

        # chart labels
        self.monthlychart.create_text(16, 8,text="Monthly Expense ($)",font=fonts["text"],anchor="nw", fill="#000000")
        months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun","Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
        #test expense data
        #expenses = [58, 36, 52, 66, 24, 31,39, 40, 32, 59, 51, 21]

        # Dynamic chart
        max_value = max(expenses)
        if max_value == 0:
            max_value = 1

        graph_top = 50
        graph_bottom = 139
        graph_height = graph_bottom - graph_top
        scale = graph_height / max_value

        #bars
        for i in range(len(expenses)):
            x1 = 18.5 + i * 28
            x2 = x1 + 15

            y1 = graph_bottom - expenses[i] * scale
            y2 = graph_bottom
            if expenses[i] > 0:
                RoundRectangle(self.monthlychart,x1, y1, x2, y2,radius=min(7.5, (y2 - y1) / 2),fill="#333333",outline="")

            # larger expense label
            amount = expenses[i]
            if amount >= 1000000000:
                amount_text = f"{amount / 1000000000:.1f}B"
            elif amount >= 1000000:
                amount_text = f"{amount / 1000000:.1f}M"
            elif amount >= 1000:
                amount_text = f"{amount / 1000:.1f}K"
            else:
                amount_text = f"{amount:g}"

            # Expense value above each bar
            self.monthlychart.create_text(x1 + 7.5, y1 - 4, text=amount_text, font=fonts["smalltext"], anchor="s", fill="#000000")

            # Month label
            self.monthlychart.create_text(x1 + 7.5, 150, text=months[i], font=fonts["smalltext"], fill="#999999")

        #yearly expense window
        self.yearlycard = tk.Canvas(self.frame,width=173,height=164,bg=self.frame["bg"],highlightthickness=0)
        self.yearlyrectangle = RoundRectangle(self.yearlycard, 0, 0, 173, 164, radius=24, fill=cardcolor, outline="")
        self.yearlycard.place(x=16, y=334)
        self.yearlycard.create_text(86.5, 30, text="Yearly Expense ($)", font=fonts["text"], anchor="n", fill="#000000")

        #calculate yearly spending
        #yearly_spending = sum(expenses)
        self.yearlycard.create_text(86.5, 82, text=f"${yearly_expense:,.2f}", font=fonts["h2"], fill=textcolour1, anchor="center")
        self.yearlycard.create_text(86.5, 114,text="Per year",font=fonts["smalltext"],fill="#999999")

        #total spend window
        self.totalcard = tk.Canvas(self.frame,width=173,height=164,bg=bgcolor,highlightthickness=0)
        self.totalrectangle = RoundRectangle(self.totalcard, 0, 0, 173, 164, radius=24, fill=cardcolor, outline="")
        self.totalcard.place(x=205, y=334)
        self.totalcard.create_text(86.5, 30, text="Total Spending ($)", font=fonts["text"], anchor="n", fill="#000000")
        
        #calculate total
        if total_spending >= 1000000000:
            total_text = f"{total_spending / 1000000000:.1f}B"
        elif total_spending >= 1000000:
            total_text = f"{total_spending / 1000000:.1f}M"
        elif total_spending >= 1000:
            total_text = f"{total_spending / 1000:.1f}K"
        else:
            total_text = f"{total_spending:.2f}"

        self.totalcard.create_text(86.5, 82, text=total_text, font=fonts["h1"], fill=textcolour1)
        self.totalcard.create_text(86.5, 114,text="All time",font=fonts["smalltext"],fill="#999999")

        # Clickable cards
        self.monthlychart.bind("<Button-1>", self.handle_monthly)
        self.yearlycard.bind("<Button-1>", self.handle_yearly)
        self.totalcard.bind("<Button-1>", self.handle_total)

        # Upcoming charges
        self.title = tk.Label(self.frame, text="Upcoming Charges:", font=fonts["h2"], fg=textcolour1, bg=bgcolor)
        self.title.place(x=26, y=516)

        # Scrollable window
        self.scroll_winow = tk.Canvas(self.frame, width=362, height=212, bg=bgcolor, highlightthickness=0)
        self.scroll_winow.bind("<MouseWheel>", self.scroll_upcoming)
        self.scroll_winow.place(x=16, y=560)

        # Scrollbar methods from:https://www.geeksforgeeks.org/python/python-tkinter-scrollbar/
        self.scrollbar = tk.Scrollbar(self.frame, orient="vertical", command=self.scroll_winow.yview)
        self.scrollbar.place(x=379, y=560, width=14, height=212)
        self.scroll_winow.config(yscrollcommand=self.scrollbar.set)

        card_height = max(212, len(upcoming) * 85)
        self.charge_frame = tk.Frame(self.scroll_winow, width=362, height=card_height, bg=bgcolor)
        self.charge_frame.bind("<MouseWheel>", self.scroll_upcoming)
        self.scroll_winow.create_window(0, 0, window=self.charge_frame, anchor="nw")

        for i in range(len(upcoming)):
            subscription = upcoming[i]

            name = subscription["name"]
            category = subscription["category"]
            cost = subscription["cost"]
            renewal = subscription["renewal_date"].strftime("%b %d")
            subtitle = f"{category} - {renewal}"
            price = f"${cost:.2f}"

            upcoming_charge = UpcomingCharge(self.charge_frame, x=0, y=i * 85, name=name, subtitle=subtitle, price=price)
            upcoming_charge.canvas.bind("<MouseWheel>", self.scroll_upcoming)

        self.scroll_winow.config(scrollregion=(0, 0, 362, card_height))


        # Bottom navigation dock
        self.dock = bottomDock(self.frame, active="dashboard")

    def scroll_upcoming(self, event):
        self.scroll_winow.yview_scroll(int(-event.delta / 120), "units")

        self.dock = bottomDock(self.frame, active="dashboard")

    def handle_monthly(self, event=None):
        print("M clicked!!")

    def handle_yearly(self, event=None):
        print("Y clicked!!")

    def handle_total(self, event=None):
        print("T clicked!!!")

    def show(self):
        self.frame.place(x=0, y=0)

    def hide(self):
        self.frame.place_forget()

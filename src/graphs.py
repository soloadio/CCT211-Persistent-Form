import tkinter as tk
from constants import fonts, textcolour1, appwidth, appheight, bgcolor
from widgets import *
from dock import bottomDock

from tkinter import * 
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


class SimpleGraphPage(Page):
    def __init__(self, master):
        self.master = master
        self.frame = tk.Frame(self.master, width=appwidth, height=appheight, bg=bgcolor)

        self.background = tk.Canvas(self.frame, width=appwidth, height=appheight, highlightthickness=0, bg="#000000")
        self.background.place(x=0, y=0)
        self.panel = RoundRectangle(self.background, 0, 78, appwidth, appheight + 60, radius=40, fill=bgcolor, outline="")

        # Application header (black area with white text on top like the wireframes)
        self.header = tk.Label(self.frame, text="Subscription Tracker",font=fonts["text"], fg="#FFFFFF", bg="#000000")
        self.header.place(x=100, y=22, width=193, height=36)

        self.title = tk.Label(self.frame, text="Expense Chart", font=fonts["h1"], fg=textcolour1, bg=bgcolor)
        self.title.place(x=26, y=86)


        # Bottom navigation dock
        self.dock = bottomDock(self.frame, active=None)

    def scroll_upcoming(self, event):
        self.scroll_winow.yview_scroll(int(-event.delta / 120), "units")

        self.dock = bottomDock(self.frame, active="dashboard")



class PieChartPage(SimpleGraphPage):
    def __init__(self, master):
        super().__init__(master)


    def plot(self, labels, sizes, colors):
        """
        Inspiration taken by https://www.geeksforgeeks.org/python/how-to-embed-matplotlib-charts-in-tkinter-gui/
        """

        self.chart_frame = tk.Frame(self.frame, bg=bgcolor)

        self.chart_frame.place(x=20, y=140, width=appwidth - 40, height=400)

        # the figure that will contain the plot
        fig = Figure(figsize = (5, 5),
                    dpi = 100, facecolor=bgcolor)

        # list of squares
        y = [i**2 for i in range(101)]

        # adding the subplot
        plot1 = fig.add_subplot(111)

        wedges, _, _ = plot1.pie(
            sizes,
            labels=labels,
            colors=colors,
            autopct="%1.1f%%",  # Display percentages
            startangle=140,
        )
        plot1.legend(wedges, labels, loc="upper center", bbox_to_anchor=(0.5, 0),
             ncols=2, frameon=False)
        plot1.set_title("Monthly Expenses")

        # # plotting the graph
        # plot1.plot(y)

        # creating the Tkinter canvas
        # containing the Matplotlib figure
        self.canvas = FigureCanvasTkAgg(fig,
                                master = self.chart_frame)  
        self.canvas.draw()

        # placing the canvas on the Tkinter window
        widget = self.canvas.get_tk_widget()
        widget.config(bg=bgcolor, highlightthickness=0)
        widget.pack(fill=tk.BOTH, expand=True)

    def show(self, labels, sizes, colors):
        self.plot(labels, sizes, colors)
        super().show()

if __name__ == "__main__":
    from constants import load_fonts

    root = tk.Tk()
    root.geometry(f"{appwidth}x{appheight}")
    load_fonts()
    my_gui = PieChartPage(root)
    my_gui.show()
    root.mainloop()

import tkinter as tk
from constants import fonts, textcolour1, appwidth, appheight, bgcolor
from widgets import *
from PIL import Image, ImageTk

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import random


class SimpleGraphPage(Page):
    def __init__(self, master):
        self.master = master
        self.frame = tk.Frame(self.master, width=appwidth, height=appheight, bg=bgcolor)

        self.background = tk.Canvas(self.frame, width=appwidth, height=appheight, highlightthickness=0, bg="#000000")
        self.background.place(x=0, y=0)
        self.panel = RoundRectangle(self.background, 0, 78, appwidth, appheight + 60, radius=40, fill=bgcolor, outline="")

        # Application header (black area with white text on top like the wireframes)
        self.header = tk.Label(self.frame, text="Subscription Tracker", font=fonts["h2"], fg="#FFFFFF", bg="#000000")
        self.header.place(x=appwidth // 2, y=39, anchor="center")

        self.title = tk.Label(self.frame, text="Expense Chart", font=fonts["h1"], fg=textcolour1, bg=bgcolor)
        self.title.place(x=26, y=86)

        backarrow_img = Image.open("assets/icons/backarrow.png")
        backarrow_img = backarrow_img.resize((24, 24), Image.LANCZOS)
        backarrow_img = backarrow_img.transpose(Image.FLIP_LEFT_RIGHT)
        self.backarrow_img = ImageTk.PhotoImage(backarrow_img)

        self.backarrow = tk.Label(self.frame, image=self.backarrow_img, bg=bgcolor)
        self.backarrow.place(x=26, y=150)

        self.backarrow.bind("<Button-1>", lambda e: self.frame.destroy())



class PieChartPage(SimpleGraphPage):
    def __init__(self, master):
        super().__init__(master)



    def plot(self, labels, sizes):
        """
        Inspiration taken by https://www.geeksforgeeks.org/python/how-to-embed-matplotlib-charts-in-tkinter-gui/
        """

        self.chart_frame = tk.Frame(self.frame, bg=bgcolor)

        self.chart_frame.place(relx=0.5, rely=0.5, anchor="center", width=appwidth - 40, height=400)

        if not sizes or sum(sizes) == 0:
            tk.Label(self.chart_frame, text="No subscriptions to chart yet", font=fonts["text"], fg="#999999", bg=bgcolor).pack(expand=True)
            return
        
        # the figure that will contain the plot
        fig = Figure(figsize = (5, 5),
                    dpi = 100, facecolor=bgcolor)

        # list of squares
        y = [i**2 for i in range(101)]

        # adding the subplot
        plot1 = fig.add_subplot(111)

        wedges, _, _ = plot1.pie(
            sizes,
            colors=[f"#{random.randint(0, 0xFFFFFF):06x}" for _ in labels],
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

    def show(self, labels, sizes):
        self.plot(labels, sizes)
        super().show()

if __name__ == "__main__":
    from constants import load_fonts

    root = tk.Tk()
    root.geometry(f"{appwidth}x{appheight}")
    load_fonts()
    my_gui = PieChartPage(root)
    my_gui.show()
    root.mainloop()

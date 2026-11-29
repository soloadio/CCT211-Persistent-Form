from login import LoginPage
from constants import load_fonts, appwidth, appheight

class View:
    def __init__(self, master):
        self.master = master
        master.title("Subscription Tracker")
        master.geometry(f"{appwidth}x{appheight}")

        load_fonts()

        loginpage = LoginPage(master)
        loginpage.show()

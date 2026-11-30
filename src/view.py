from login import LoginPage
from register import RegisterPage
from constants import load_fonts, appwidth, appheight

class View:
    def __init__(self, master):
        self.master = master
        master.title("Subscription Tracker")
        master.geometry(f"{appwidth}x{appheight}")

        load_fonts()

        self.loginpage = LoginPage(master)
        self.loginpage.show()

        self.registerpage = RegisterPage(master)
        self.registerpage.show()
        self.registerpage.hide()

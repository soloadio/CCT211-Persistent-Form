from login import LoginPage
from register import RegisterPage
from constants import load_fonts, appwidth, appheight
from dashboard import DashboardPage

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

    def show_dashboard(self, expenses, yearly_expense, total_spending, upcoming):
        self.dashboardpage = DashboardPage(self.master,expenses,yearly_expense,total_spending,upcoming)
        self.dashboardpage.show()
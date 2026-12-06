from login import LoginPage, RegisterPage
from constants import load_fonts, appwidth, appheight
from dashboard import DashboardPage
from manage import ManagePage
from newsub import NewSubPage
from editsub import EditSubPage
from graphs import PieChartPage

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

        self.managepage = ManagePage(master)
        self.managepage.show()
        self.managepage.hide()

        self.newsubpage = NewSubPage(master)
        self.newsubpage.show()
        self.newsubpage.hide()

        self.editpage = EditSubPage(master)
        self.editpage.show()
        self.editpage.hide()

        self.dashboardpage = None

        self.piechartpage = PieChartPage(master)
        self.piechartpage.hide()

    def setup_dashboard(self, expenses, yearly_expense, total_spending, upcoming):
        self.dashboardpage = DashboardPage(self.master,expenses,yearly_expense,total_spending,upcoming)
        self.dashboardpage.show()
        self.dashboardpage.hide()

    
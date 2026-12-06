from login import LoginPage, RegisterPage
import random

class Controller:
    def __init__(self, model, view):
        self.model = model
        self.view = view
        self.username = None
        self.setup_dashboard()
        self.setup_buttons()


    def setup_buttons(self):
        self.view.loginpage.entry.set_command(lambda: self.handle_entrypage(self.view.loginpage))
        self.view.loginpage.label1.bind("<Button-1>", lambda x: self.handle_switch_entrypage(self.view.loginpage, self.view.registerpage))
        self.view.loginpage.entrylabel.bind("<Button-1>", lambda x: self.handle_switch_entrypage(self.view.loginpage, self.view.registerpage))

        self.view.registerpage.entry.set_command(lambda: self.handle_entrypage(self.view.registerpage))
        self.view.registerpage.label1.bind("<Button-1>", lambda x: self.handle_switch_entrypage(self.view.registerpage, self.view.loginpage))
        self.view.registerpage.entrylabel.bind("<Button-1>", lambda x: self.handle_switch_entrypage(self.view.registerpage, self.view.loginpage))

        self.view.managepage.set_delete_command(self.handle_delete_subscription)
        self.view.managepage.dock.set_dashboard_command(self.handle_switch_to_dashboard)
        self.view.managepage.dock.set_add_command(self.handle_switch_to_newsub_from_manage)

        self.view.newsubpage.set_save_command(self.handle_add_subscription)
        self.view.newsubpage.dock.set_dashboard_command(self.handle_switch_to_dashboard_from_newsub)
        self.view.newsubpage.dock.set_manage_command(self.handle_switch_to_manage_from_newsub)

        self.view.managepage.set_edit_command(self.handle_switch_to_edit)
        self.view.editpage.set_back_command(self.handle_edit_back)
        self.view.editpage.set_save_command(self.handle_save_edit)

        self.view.piechartpage.dock.set_dashboard_command(self.handle_switch_to_dashboard_from_piechartpage)
        self.view.piechartpage.dock.set_manage_command(self.handle_switch_to_manage_from_piechartpage)


        # #clickable cards
        self.view.dashboardpage.monthlychart.bind("<Button-1>", self.handle_monthly)
        self.view.dashboardpage.yearlycard.bind("<Button-1>", self.handle_yearly)
        self.view.dashboardpage.totalcard.bind("<Button-1>", self.handle_total)

        self.view.dashboardpage.scroll_winow.bind("<MouseWheel>", self.handle_scrollupcoming)

        self.view.dashboardpage.charge_frame.bind("<MouseWheel>", self.handle_scrollupcoming)

        self.view.dashboardpage.dock.set_manage_command(self.handle_switch_to_manage)
        self.view.dashboardpage.dock.set_add_command(self.handle_switch_to_newsub_from_dashboard)



    def handle_switch_entrypage(self, hidepage, showpage, event=None):
        hidepage.hide()
        showpage.show()


    def handle_entrypage(self, entrypage):
        username = entrypage.username.get()
        password = entrypage.password.get()
        if isinstance(entrypage, LoginPage) and self.model.validate_user(username, password):
            self.username = username
            entrypage.hide()
            self.view.dashboardpage.show()
        elif isinstance(entrypage, RegisterPage) and self.model.add_user(username, password):
            self.username = username
            entrypage.hide()
            self.view.dashboardpage.show()
        else:
            entrypage.show_error()


    def handle_input_error(self):
        pass


    def setup_dashboard(self):
        expenses, yearly_expense, total_spending, upcoming = self.model.get_dashboard_data(self.username)
        self.view.setup_dashboard(expenses, yearly_expense, total_spending, upcoming)

    # def show_dashboard(self):
    #     expenses, yearly_expense, total_spending, upcoming = self.model.get_dashboard_data(self.username)
    #     self.view.show_dashboard(expenses, yearly_expense, total_spending, upcoming)
    #     self.view.dashboardpage.dock.set_manage_command(self.handle_switch_to_manage)
    #     self.view.dashboardpage.dock.set_add_command(self.handle_switch_to_newsub_from_dashboard)

    def handle_switch_to_manage(self):
        self.view.dashboardpage.hide()
        self.view.managepage.load(self.model.get_subscriptions(self.username))
        self.view.managepage.show()

    def handle_switch_to_dashboard(self):
        self.view.managepage.hide()
        self.view.dashboardpage.show()

    def handle_switch_to_newsub_from_dashboard(self):
        self.view.dashboardpage.hide()
        self.view.newsubpage.show()

    def handle_switch_to_newsub_from_manage(self):
        self.view.managepage.hide()
        self.view.newsubpage.show()

    def handle_switch_to_dashboard_from_newsub(self):
        self.view.newsubpage.hide()
        self.view.dashboardpage.show()

    def handle_switch_to_manage_from_newsub(self):
        self.view.newsubpage.hide()
        self.view.managepage.load(self.model.get_subscriptions(self.username))
        self.view.managepage.show()


    def handle_switch_to_dashboard_from_piechartpage(self):
        self.view.piechartpage.hide()
        self.view.dashboardpage.show()


    def handle_switch_to_manage_from_piechartpage(self):
        self.view.piechartpage.hide()
        self.view.managepage.load(self.model.get_subscriptions(self.username))
        self.view.managepage.show()

    def handle_add_subscription(self, name, cost, category, repetition, start_date, end_date=None):
        added = self.model.add_subscription(
            self.username,
            name,
            cost,
            category,
            repetition,
            start_date,
            end_date,
        )
        if added:
            self.handle_switch_to_manage_from_newsub()
        return added

    def handle_delete_subscription(self, name):
        self.model.remove_subscription(self.username, name)
        self.view.managepage.load(self.model.get_subscriptions(self.username))

    def handle_switch_to_edit(self, name):
        data = self.model.get_subscriptions(self.username)[name]
        self.view.editpage.load(name, data)
        self.view.managepage.hide()
        self.view.editpage.show()

    def handle_edit_back(self):
        self.view.editpage.hide()
        self.view.managepage.load(self.model.get_subscriptions(self.username))
        self.view.managepage.show()

    def handle_save_edit(self, name, cost, category, repetition, start_date, end_date):
        saved = self.model.edit_subscription(self.username, name, cost, category, repetition, start_date, end_date)
        if saved:
            self.view.managepage.load(self.model.get_subscriptions(self.username))
            self.view.editpage.hide()
            self.view.managepage.show()
        return saved

    def handle_scrollupcoming(self, event):
        self.view.dashboardpage.scroll_upcoming(event)

    def handle_monthly(self, event=None):
        print("M clicked!!")
        self.view.dashboardpage.hide()

        expenses, yearly_expense, total_spending, upcoming = self.model.get_dashboard_data(self.username)
        subscriptions = self.model.get_subscriptions(self.username)
        print(subscriptions)
        print(type(subscriptions))


        labels = [x for x in subscriptions]
        sizes = [subscriptions[x]['cost']/total_spending for x in subscriptions]
        # generates a random hexcolor for each label, should be the colour of the category group.
        colors = [f"#{random.randint(0, 0xFFFFFF):06x}" for x in range(len(sizes))]

        self.view.piechartpage.show(labels, sizes, colors)

    def handle_yearly(self, event=None):
        print("Y clicked!!")

    def handle_total(self, event=None):
        print("T clicked!!!")
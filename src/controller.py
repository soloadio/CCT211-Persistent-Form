from login import LoginPage, RegisterPage

class Controller:
    def __init__(self, model, view):
        self.model = model
        self.view = view
        self.username = None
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

    def handle_switch_entrypage(self, hidepage, showpage, event=None):
        hidepage.hide()
        showpage.show()


    def handle_entrypage(self, entrypage):
        username = entrypage.username.get()
        password = entrypage.password.get()
        if isinstance(entrypage, LoginPage) and self.model.validate_user(username, password):
            self.username = username
            entrypage.hide()
            self.show_dashboard()
        elif isinstance(entrypage, RegisterPage) and self.model.add_user(username, password):
            self.username = username
            entrypage.hide()
            self.show_dashboard()
        else:
            entrypage.show_error()


    def handle_input_error(self):
        pass

    def show_dashboard(self):
        expenses, yearly_expense, total_spending, upcoming = self.model.get_dashboard_data(self.username)
        self.view.show_dashboard(expenses, yearly_expense, total_spending, upcoming)
        self.view.dashboardpage.dock.set_manage_command(self.handle_switch_to_manage)
        self.view.dashboardpage.dock.set_add_command(self.handle_switch_to_newsub_from_dashboard)

    def handle_switch_to_manage(self):
        self.view.dashboardpage.hide()
        self.view.managepage.load(self.model.get_subscriptions(self.username))
        self.view.managepage.show()

    def handle_switch_to_dashboard(self):
        self.view.managepage.hide()
        self.show_dashboard()

    def handle_switch_to_newsub_from_dashboard(self):
        self.view.dashboardpage.hide()
        self.view.newsubpage.show()

    def handle_switch_to_newsub_from_manage(self):
        self.view.managepage.hide()
        self.view.newsubpage.show()

    def handle_switch_to_dashboard_from_newsub(self):
        self.view.newsubpage.hide()
        self.show_dashboard()

    def handle_switch_to_manage_from_newsub(self):
        self.view.newsubpage.hide()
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


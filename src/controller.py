class Controller:
    def __init__(self, model, view):
        self.model = model
        self.view = view
        self.username = None
        self.setup_buttons()


    def setup_buttons(self):
        self.view.loginpage.login.set_command(self.handle_login)
        self.view.loginpage.label1.bind("<Button-1>", self.handle_switch_to_register)
        self.view.loginpage.registerlabel.bind("<Button-1>", self.handle_switch_to_register)

        self.view.registerpage.register.set_command(self.handle_register)
        self.view.registerpage.label1.bind("<Button-1>", self.handle_switch_to_login)
        self.view.registerpage.loginlabel.bind("<Button-1>", self.handle_switch_to_login)

        self.view.managepage.set_delete_command(self.handle_delete_subscription)
        self.view.managepage.dock.set_dashboard_command(self.handle_switch_to_dashboard)


    def handle_switch_to_register(self, event=None):
        self.view.loginpage.hide()
        self.view.registerpage.show()

    def handle_switch_to_login(self, event=None):
        self.view.registerpage.hide()
        self.view.loginpage.show()

    def handle_login(self):
        username = self.view.loginpage.username.get()
        password = self.view.loginpage.password.get()
        if self.model.db.validate_user(username, password):
            print("you logged in lol")
            self.username = username
            self.view.loginpage.hide()
            self.show_dashboard()
        else:
            self.view.loginpage.show_error()

    def handle_register(self):
        username = self.view.registerpage.username.get()
        password = self.view.registerpage.password.get()

        if self.model.add_user(username, password):
            print("you registered")
        else:
            print("invalid password")


    def handle_input_error(self):
        pass

    def show_dashboard(self):
        expenses, yearly_expense, total_spending, upcoming = self.model.get_dashboard_data(self.username)
        self.view.show_dashboard(expenses, yearly_expense, total_spending, upcoming)
        self.view.dashboardpage.dock.set_manage_command(self.handle_switch_to_manage)

    def handle_switch_to_manage(self):
        self.view.dashboardpage.hide()
        self.view.managepage.load(self.model.get_subscriptions(self.username))
        self.view.managepage.show()

    def handle_switch_to_dashboard(self):
        self.view.managepage.hide()
        self.show_dashboard()

    def handle_delete_subscription(self, name):
        self.model.remove_subscription(self.username, name)
        self.view.managepage.load(self.model.get_subscriptions(self.username))


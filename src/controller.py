class Controller:
    def __init__(self, model, view):
        self.model = model
        self.view = view
        self.username = None
        self.setup_buttons()


    def setup_buttons(self):
        self.view.loginpage.login.set_command(lambda: self.handle_entrypage(self.view.loginpage))
        self.view.loginpage.label1.bind("<Button-1>", lambda x: self.handle_switch_entrypage(self.view.loginpage, self.view.registerpage))
        self.view.loginpage.registerlabel.bind("<Button-1>", lambda x: self.handle_switch_entrypage(self.view.loginpage, self.view.registerpage))

        self.view.registerpage.register.set_command(lambda: self.handle_entrypage(self.view.registerpage))
        self.view.registerpage.label1.bind("<Button-1>", lambda x: self.handle_switch_entrypage(self.view.registerpage, self.view.loginpage))
        self.view.registerpage.loginlabel.bind("<Button-1>", lambda x: self.handle_switch_entrypage(self.view.registerpage, self.view.loginpage))

        self.view.managepage.set_delete_command(self.handle_delete_subscription)
        self.view.managepage.dock.set_dashboard_command(self.handle_switch_to_dashboard)


    def handle_switch_entrypage(self, hidepage, showpage, event=None):
        hidepage.hide()
        showpage.show()

    # def handle_switch_to_login(self, event=None):
    #     self.view.registerpage.hide()
    #     self.view.loginpage.show()

    def handle_entrypage(self, entrypage):
        username = entrypage.username.get()
        password = entrypage.password.get()
        if self.model.db.validate_user(username, password):
            self.username = username
            entrypage.hide()
            self.show_dashboard()
        else:
            entrypage.show_error()

    # def handle_register(self):
    #     username = self.view.registerpage.username.get()
    #     password = self.view.registerpage.password.get()

    #     if self.model.add_user(username, password):
    #         self.username = username
    #         self.view.registerpage.hide()
    #         self.show_dashboard()
    #     else:
    #         self.view.registerpage.show_error()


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


class Controller:
    def __init__(self, model, view):
        self.model = model
        self.view = view

        self.setup_buttons()


    def setup_buttons(self):
        self.view.loginpage.login.set_command(self.handle_login)
        self.view.loginpage.label1.bind("<Button-1>", self.handle_switch_to_register)
        self.view.loginpage.registerlabel.bind("<Button-1>", self.handle_switch_to_register)

        self.view.registerpage.register.set_command(self.handle_register)
        self.view.registerpage.label1.bind("<Button-1>", self.handle_switch_to_login)
        self.view.registerpage.loginlabel.bind("<Button-1>", self.handle_switch_to_login)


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
            expenses, yearly_expense, total_spending, upcoming = self.model.get_dashboard_data(username)
            self.view.loginpage.hide()
            self.view.show_dashboard(expenses, yearly_expense, total_spending, upcoming)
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

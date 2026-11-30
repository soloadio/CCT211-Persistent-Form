class Controller:
    def __init__(self, model, view):
        self.model = model
        self.view = view

        self.setup_buttons()


    def setup_buttons(self):
        self.view.loginpage.login.set_command(self.handle_login)

    def handle_login(self):
        username = self.view.loginpage.username.get()
        password = self.view.loginpage.password.get()

        if username and password:
            print("you logged in lol")
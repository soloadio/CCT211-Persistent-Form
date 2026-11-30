from database import Database

class Model:
    def __init__(self):
        self.db = Database()


    def add_user(self, username, password):
        return self.db.add_user(username, password)

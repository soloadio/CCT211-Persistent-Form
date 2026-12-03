from database import Database

class Model:
    def __init__(self):
        self.db = Database()


    def add_user(self, username, password):
        return self.db.add_user(username, password)

    def validate_user(self, username, password):
        return self.db.validate_user(username, password)

    def get_subscriptions(self, username):
        return self.db.get_subscriptions(username)

    def remove_subscription(self, username, name):
        return self.db.remove_subscription(username, name)

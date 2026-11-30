import os
import json

class Database:
    def __init__(self):
        folder = os.path.dirname(__file__)
        self.db_path = os.path.join(folder, 'database.json')

        if os.path.exists(self.db_path):
            with open(self.db_path, "r") as db:
                self.users = json.load(db)
        else:
            self.users = {}

    def get_user(self, username):
        return self.users.get(username)

    def add_user(self, username, password):
        if username not in self.users:
            self.users[username] = [password, {}]
            self._save_db()
            return True
        return False

    def remove_user(self, username, password):
        if username in self.users and self.users[username][0] == password:
            del self.users[username]
            self._save_db()
            return True
        return False

    def add_subscription(self, username, subscription_name, subscription_data):
        if username in self.users and subscription_name not in self.users[username][1]:
                self.users[username][1][subscription_name] = subscription_data
                self._save_db()
                return True
        return False

    def remove_subscription(self, username, subscription_name):
        if username in self.users and subscription_name in self.users[username][1]:
            del self.users[username][1][subscription_name]
            self._save_db()
            return True
        return False

    def update_subscription(self, username, subscription_name, subscription_data):
        if username in self.users and subscription_name in self.users[username][1]:
            self.users[username][1][subscription_name] = subscription_data
            self._save_db()
            return True
        return False

    def format_subscription_data(self, cost, category, repetition, start_date, end_date=None):
        return {
            "cost": cost,
            "category": category,
            "repetition": repetition,
            "start_date": start_date,
            "end_date": end_date
        }

    def _save_db(self):
        with open(self.db_path, "w") as db:
            json.dump(self.users, db, indent=4)

    def __str__(self):
        return json.dumps(self.users, indent=4)

if __name__ == "__main__":

    users = {
        "user1": [
            "password1",
            {
                "Spotify": {
                    "cost": 9.99,
                    "category": "Streaming & Entertainment",
                    "repetition": 30,
                    "start_date": "2023-01-01",
                    "end_date": "2023-12-31"
                },
                "Amazon Prime": {
                    "cost": 12.99,
                    "category": "Shopping",
                    "repetition": 365,
                    "start_date": "2023-01-01",
                    "end_date": None
                }
            }
        ],
        "user2": [
            "password2",
            {
                "Netflix": {
                    "cost": 15.99,
                    "category": "Streaming & Entertainment",
                    "repetition": 30,
                    "start_date": "2023-01-01",
                    "end_date": "2023-12-31"
                }
            }
        ]
    }

    folder = os.path.dirname(__file__)
    file_path = os.path.join(folder, 'database.json')

    with open(file_path, "w") as db:
        json.dump(users, db, indent=4)

    db = Database()
    print(db)
    print("-----------------------------------------------------------------")
    db.remove_user("user2", "password2")
    print(db)

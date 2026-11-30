import os
import json
from copy import deepcopy
from datetime import date


categories = [
    "Cloud & Security",
    "Education",
    "Finance",
    "Food",
    "Gaming",
    "Health",
    "News & Reading",
    "Shopping",
    "Software & Productivity",
    "Streaming & Entertainment",
    "Telecom",
    "Transportation",
    "Utilities",
    "Others"
]


class Database:
    def __init__(self):
        folder = os.path.dirname(__file__)
        self.db_path = os.path.join(folder, 'database.json')

        if os.path.exists(self.db_path):
            with open(self.db_path, "r") as db:
                self.users = json.load(db)
                for user in self.users:
                    for subscription in self.users[user][1]:
                        self.users[user][1][subscription]["start_date"] = date.fromisoformat(self.users[user][1][subscription]["start_date"])
                        if self.users[user][1][subscription]["end_date"] is not None:
                            self.users[user][1][subscription]["end_date"] = date.fromisoformat(self.users[user][1][subscription]["end_date"])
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
        if not isinstance(cost, (int, float)) or cost < 0:
            raise ValueError("Cost must be a non-negative number.")

        if category not in categories:
            raise ValueError(f"Category must be one of the following: {', '.join(categories)}")

        if not isinstance(repetition, int) or repetition <= 0:
            raise ValueError("Repetition must be a positive integer.")

        if not isinstance(start_date, str):
            raise ValueError("start_date must be a string in YYYY-MM-DD format.")
        try:
            start_date_object = date.fromisoformat(start_date)
        except ValueError as exc:
            raise ValueError(f"Invalid start_date '{start_date}'. Use YYYY-MM-DD.")

        if end_date is not None:
            if not isinstance(end_date, str):
                raise ValueError("end_date must be a string in YYYY-MM-DD format or None.")
            try:
                end_date_object = date.fromisoformat(end_date)
            except ValueError as exc:
                raise ValueError(f"Invalid end_date '{end_date}'. Use YYYY-MM-DD.")
            if end_date_object < start_date_object:
                raise ValueError("end_date cannot be earlier than start_date.")

        return {
            "cost": float(cost),
            "category": category,
            "repetition": repetition,
            "start_date": start_date_object,
            "end_date": end_date_object if end_date is not None else None
        }


    def check_memory_with_database(self):
        with open(self.db_path, "r") as db: # raise FileNotFoundError if the file doesn't exist
            current_db = json.load(db)
            for user in current_db:
                for subscription in current_db[user][1]:
                    current_db[user][1][subscription]["start_date"] = date.fromisoformat(current_db[user][1][subscription]["start_date"])
                    if current_db[user][1][subscription]["end_date"] is not None:
                        current_db[user][1][subscription]["end_date"] = date.fromisoformat(current_db[user][1][subscription]["end_date"])
            return self.users == current_db


    def _save_db(self):
        with open(self.db_path, "w") as db:
            copy = deepcopy(self.users)
            for user in copy:
                for subscription in copy[user][1]:
                    copy[user][1][subscription]["start_date"] = copy[user][1][subscription]["start_date"].isoformat()
                    if copy[user][1][subscription]["end_date"] is not None:
                        copy[user][1][subscription]["end_date"] = copy[user][1][subscription]["end_date"].isoformat()

            json.dump(copy, db, indent=4)


    def __str__(self):
        copy = deepcopy(self.users)
        for user in copy:
            for subscription in copy[user][1]:
                copy[user][1][subscription]["start_date"] = copy[user][1][subscription]["start_date"].isoformat()
                if copy[user][1][subscription]["end_date"] is not None:
                    copy[user][1][subscription]["end_date"] = copy[user][1][subscription]["end_date"].isoformat()
        return json.dumps(copy, indent=4)


if __name__ == "__main__":

    # Create a testing database with some sample users and subscriptions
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

    # Testing the Database class
    db = Database()
    print(db.check_memory_with_database())
    print(db)
    print("-----------------------------------------------------------------")
    db.add_user("user3", "password3")
    print(db.check_memory_with_database())
    print(db)
    print("-----------------------------------------------------------------")
    db.remove_user("user3", "password3")
    print(db.check_memory_with_database())
    print(db)
    print("-----------------------------------------------------------------")
    db.add_subscription("user1", "Hulu", db.format_subscription_data(11.99, "Streaming & Entertainment", 30, "2023-01-01"))
    db.add_subscription("user2", "Hulu", db.format_subscription_data(11.99, "Streaming & Entertainment", 30, "2023-01-01", "2023-12-31"))
    print(db.check_memory_with_database())
    print(db)
    print("-----------------------------------------------------------------")
    db.remove_subscription("user1", "Hulu")
    print(db.check_memory_with_database())
    print(db)
    print("-----------------------------------------------------------------")
    db.update_subscription("user2", "Hulu", db.format_subscription_data(999999999.00, "Streaming & Entertainment", 30, "2023-01-01"))
    print(db.check_memory_with_database())
    print(db)

from database import Database
from expenses import Spending

class Model:
    def __init__(self):
        self.db = Database()
        self.sd = Spending()

    def add_user(self, username, password):
        return self.db.add_user(username, password)

    def get_dashboard_data(self, username):
        subscriptions = self.db.get_subscriptions(username)
        expenses, total_spending = self.sd.calculate_expenses(subscriptions)
        yearly_expense = self.sd.calculate_yearly(expenses)
        upcoming = self.sd.get_upcoming_charges(subscriptions)

        return expenses, yearly_expense, total_spending, upcoming
    
    def validate_user(self, username, password):
        return self.db.validate_user(username, password)

    def get_subscriptions(self, username):
        return self.db.get_subscriptions(username)

    def remove_subscription(self, username, name):
        return self.db.remove_subscription(username, name)

    def add_subscription(self, username, name, cost, category, repetition, start_date, end_date=None):
        subscription_data = self.db.format_subscription_data(
            cost,
            category,
            repetition,
            start_date,
            end_date,
        )
        return self.db.add_subscription(username, name, subscription_data)

    def edit_subscription(self, username, name, cost, category, repetition, start_date, end_date):
        data = self.db.format_subscription_data(cost, category, repetition, start_date, end_date)
        return self.db.update_subscription(username, name, data)

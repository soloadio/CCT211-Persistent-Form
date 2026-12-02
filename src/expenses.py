from datetime import date, timedelta


class Spending:
    def calculate_expenses(self, subscriptions):
        today = date.today()
        monthly_expenses = [0] * 12
        total_spending = 0

        for name in subscriptions:
            subscription = subscriptions[name]

            cost = subscription["cost"]
            repetition = subscription["repetition"]
            payment_date = subscription["start_date"]
            end_date = subscription["end_date"]
            last_date = date(today.year, 12, 31)

            if end_date is not None and end_date < last_date:
                last_date = end_date

            #method to calculate the time based on: https://docs.python.org/3/library/datetime.html
            while payment_date <= last_date:

                # Monthly expenses for the current year
                if payment_date.year == today.year:
                    monthly_expenses[payment_date.month - 1] += cost

                # Total spending up to today
                if payment_date <= today:
                    total_spending += cost

                # Move to the next payment date
                payment_date += timedelta(days=repetition)

        return monthly_expenses, total_spending

    def calculate_yearly(self, expenses):
        return sum(expenses)

    def calculate_monthly_average(self, yearly_expense):
        return yearly_expense / 12

    def get_upcoming_charges(self, subscriptions):
        today = date.today()
        upcoming = []

        for name in subscriptions:
            subscription = subscriptions[name]

            cost = subscription["cost"]
            category = subscription["category"]
            repetition = subscription["repetition"]
            payment_date = subscription["start_date"]
            end_date = subscription["end_date"]

            if end_date is not None and end_date < today:
                continue

            while payment_date < today:
                payment_date += timedelta(days=repetition)

            if end_date is not None and payment_date > end_date:
                continue

            upcoming.append({"name": name,"cost": cost,"category": category,"renewal_date": payment_date,"repetition": repetition})
        return upcoming
class Agent:

    def __init__(self, UID, role, balance, weekly_income, weekly_expenses):
        self.UID = UID
        self.role = role
        self.balance = balance
        self.weekly_income = weekly_income
        self.weekly_expenses = weekly_expenses

    def __str__(self):
        return f"{self.UID, self.role, self.balance}"

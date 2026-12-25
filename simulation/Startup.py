class Startup:
    def __init__(self, startupID, name, ownerUID, initialCapital, weeklyexpense):
        self.startupID = startupID
        self.name = name
        self.ownerUID = ownerUID
        self.initialCapital = initialCapital
        self.weeklyexpense = weeklyexpense
        self.balance = 0
        self.totalRevenue = 0 
        self.totalExpenses = 0
        self.status = "Active"
        self.shareholders = {ownerUID : 100}


    def __str__(self):
        return f"{self.startupID} | {self.name} | {self.ownerUID}"
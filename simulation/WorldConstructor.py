class World:

    def __init__(self, week, agents):
        self.week = week    
        self.agents = {agent.UID: agent for agent in agents}
        self.transactions = []

    def displayWorld(self):
        print(f"It is Week: {self.week}")
        for value in self.agents.values():
            print(value)
    
    def advanceWeek(self):
        self.week += 1
        print(f"Time has passed by a week, and it is Week: {self.week}")

        for agent in self.agents.values():
            agent.balance += agent.weekly_income
            agent.balance -= agent.weekly_expenses

        for value in self.agents.values():
            print(value)

    def purchase(self, buyerID, sellerID, price):
        status = "accepted"

        if self.agents[buyerID].balance < price:
            print(f"{buyerID} doesn't have enough money")
            status = "rejected"
        else:
            self.agents[buyerID].balance -= price
            self.agents[sellerID].balance += price

            print(f"Agent {buyerID} has bought a product worth ${price} from Agent {sellerID}")

        transactionRecord = {
            "week": self.week,
            "buyer": self.agents[buyerID].UID,
            "seller": self.agents[sellerID].UID,
            "price": price,
            "status": status
            }   

        self.transactions.append(transactionRecord)

    def displayTransactions(self):
        for transaction in self.transactions:
            print(transaction)
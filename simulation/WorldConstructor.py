from .Startup import Startup
class World:
    def __init__(self, week, agents, startups, products):
        self.week = week    
        self.agents = {agent.UID: agent for agent in agents}
        self.transactions = []
        self.startups = {startup.startupID: startup for startup in startups}
        self.products = {product.productID: product for product in products}
        self.nextStartupID = max((int(startupid[1:]) for startupid in self.startups.keys()), default=0) + 1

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

        for startup in self.startups.values():
            if startup.status == "Bankrupt":
                continue
            elif startup.balance >= startup.weeklyexpense:
                startup.balance -= startup.weeklyexpense
                startup.totalExpenses += startup.weeklyexpense
            else:
                print(f"{startup.name} can no longer afford to run and is now Bankrupt")
                startup.status = "Bankrupt"
                statusRecord = {"week" : self.week,
                                "type" : "bankruptcy",
                                "startup" : startup.startupID,
                                "remainingBalance": startup.balance,
                                "totalRevenue" : startup.totalRevenue,
                                "totalExpenses" : startup.totalExpenses}
                self.transactions.append(statusRecord)

        print("-------------------------------------------------------")

    def purchase(self, buyerID, productID):
        status = "accepted"

        #Check if the product exists
        if productID not in self.products:
            print("Product doesn't exist or was bought")
            status = "rejected"
            seller = None
            price = None
        else:
            product = self.products[productID]
            price = self.products[productID].price
            seller = self.startups[self.products[productID].startupID]

            #Check if the agent has enough money
            if seller.status == "Bankrupt":
                print("Startup has gone bankrupt, can't buy product")
                status = "rejected"
            elif self.agents[buyerID].balance < price:
                print(f"{buyerID} doesn't have enough money")
                status = "rejected"
            else:
                self.agents[buyerID].balance -= price
                seller.balance += price
                seller.totalRevenue += price

                print(f"Agent {buyerID} has bought {product.productName} worth ${price} from {seller.name}")

        transactionRecord = {
            "week": self.week,
            "type": "purchase",
            "product": productID,
            "buyer": self.agents[buyerID].UID,
            "seller": seller.startupID if seller is not None else None,
            "price": price,
            "status": status
            }   

        self.transactions.append(transactionRecord)

    def displayTransactions(self):
        for transaction in self.transactions:
            print(transaction)

    def displayMarketplace(self):
        print("Marketplace: ")
        for value in self.products.values():
            if self.startups[value.startupID].status == "Bankrupt":
                continue
            else:
                print(f"{self.startups[value.startupID].name} | {value.productName} | {value.price} | {value.productID}")
        print("**************************")

    def fund(self, startup, amount):
        status = "accepted"
        founder = self.agents[startup.ownerUID]

        if startup.status == "Bankrupt":
            print("Rejected because startup is bankrupt")
            status = "rejected"
        elif founder.balance < amount or amount <= 0:
            print("Founder doesn't have enough money")
            status = "rejected"
        else:
            founder.balance -= amount
            startup.balance += amount

        transactionRecord = {
            "week": self.week,
            "type": "funding",
            "startup": startup.startupID,
            "founder": founder.UID if founder is not None else None,
            "amount": amount,
            "status": status
            }  

        self.transactions.append(transactionRecord)
        return status == "accepted"

    def displayStartupFinances(self):
        for startup in self.startups.values():
            print(f"{startup.name} | {startup.startupID}")
            print(f"Initial Capital: {startup.initialCapital}")
            print(f"Balance: {startup.balance}")
            print(f"Total Revenue: {startup.totalRevenue}")
            print(f"Total Expenses: {startup.totalExpenses}")
            print(f"Profit so far: {startup.totalRevenue - startup.totalExpenses}")
            print(startup.status)
            for key, value in startup.shareholders.items():
                print(f"{key} | {value}%")
            print("------------------------------------------------ ")

    def invest(self, investorID, startupID, amount, equitypercent):
        if startupID not in self.startups or investorID not in self.agents:
            print("Nothing happened, because either party doesn't exist")
            status = "rejected"
        else:
            startup = self.startups[startupID]
            investor = self.agents[investorID]

            if startup.status == "Bankrupt":
                print("Rejected because startup is bankrupt")
                status = "rejected"
            elif investor.balance < amount or amount <= 0:
                print("The investor doesn't have enough money or the amount given was negative")
                status = "rejected"
            elif not(0 < equitypercent < 100):
                print("Investor exceeded the equity max")
                status = "rejected"
            else:
                investor.balance -= amount
                startup.balance += amount
                status = "accepted"

                for shareholders, equityamount in startup.shareholders.items():
                    startup.shareholders[shareholders] = equityamount * ((100-equitypercent) / 100)

                if investorID in startup.shareholders:
                    startup.shareholders[investorID] += equitypercent
                else:
                    startup.shareholders[investorID] = equitypercent

        transactionRecord = {
            "week": self.week,
            "type": "investment",
            "startup": startupID,
            "investor": investorID,
            "amount": amount,
            "equity percent" : equitypercent,
            "status": status
            }
        self.transactions.append(transactionRecord)
        return status == "accepted"


    def startAStartup(self, ownerUID, name, initialCapital, weeklyexpense):
        status = "rejected"
        
        if ownerUID not in self.agents:
            print("Can't create a startup with no founder")
        else:
            if initialCapital <= 0:
                print("Can't fund a startup with zero money or negative money, ")
            elif weeklyexpense < 0:
                print("Yeah bruh ight u aint slick, you can't fund a startup with negative weekly balance")
            else:
                startup = Startup(f"S{self.nextStartupID:03d}", name, ownerUID, initialCapital, weeklyexpense)
                
                if self.fund(startup, initialCapital):
                    self.startups[startup.startupID] = startup
                    self.nextStartupID += 1
                    status = "accepted"
                else:
                    print("Rejected, owner does not have enough money to fund the startup")

        transactionRecord = {
            "week": self.week,
            "type": "Starting a startup",
            "startup": startup.startupID if status == "accepted" else None,
            "name" : name,
            "weekly expenses" : weeklyexpense,
            "initial capital" : initialCapital,
            "founder": ownerUID if ownerUID is not None else None,
            "status": status
        }  

        self.transactions.append(transactionRecord)
                






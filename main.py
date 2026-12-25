from simulation.Agents import Agent
from simulation.WorldConstructor import World
from simulation.Startup import Startup
from simulation.Product import Product

Agent1 = Agent("001", "Founder", 1000, 0, 100)
Agent2 = Agent("002", "Investor", 10000, 0, 0)
Agent3 = Agent("003", "Customer", 500, 100, 0)
Agent4 = Agent("004", "Customer", 200, 50, 0)
Agent5 = Agent("005", "Investor", 5000, 0, 0)


Startup1 = Startup("S001", "Productivity Inc.", Agent1.UID, 400, 150)
Product1 = Product("P001", "To-Do-List", 300, 75, Startup1.startupID)
Product2 = Product("P002", "Calender App", 250, 60, Startup1.startupID)

currentWorld = World(0, agents=[Agent1, Agent2, Agent3, Agent4, Agent5], startups=[Startup1], products=[Product1, Product2])


currentWorld.fund(Startup1, Startup1.initialCapital)

currentWorld.startAStartup("003", "CloudLight", 200, 40)

#Test for starting a startup
currentWorld.startAStartup("999", "TestStartup", 100, 50)
currentWorld.startAStartup("003", "TestStartup", 1000, 50)
currentWorld.startAStartup("003", "TestStartup", -100, 50)
currentWorld.startAStartup("003", "TestStartup", 100, -50)
currentWorld.startAStartup("003", "TestStartup", 100, 0)

currentWorld.displayMarketplace()
currentWorld.displayStartupFinances()
currentWorld.displayTransactions()

currentWorld.advanceWeek()
currentWorld.displayMarketplace()
currentWorld.displayStartupFinances()
currentWorld.displayTransactions()





''' Testing stuff
currentWorld.displayWorld()
currentWorld.advanceWeek()
currentWorld.purchase(Agent1.UID, Agent2.UID, 300)
currentWorld.purchase(Agent4.UID, Agent2.UID, 300)
currentWorld.displayWorld()
currentWorld.displayTransactions()

currentWorld.purchase("003", "P001")
currentWorld.purchase("004", "P001")
currentWorld.purchase("004", "P002")
currentWorld.purchase("003", "P999")
currentWorld.displayWorld()
currentWorld.displayTransactions()
currentWorld.purchase("003", "P001")
currentWorld.purchase("004", "P001")
currentWorld.purchase("004", "P002")
currentWorld.purchase("003", "P999")

currentWorld.displayWorld()
currentWorld.displayTransactions()
currentWorld.displayStartupFinances()
'''

'''
currentWorld.invest("002", "S001", 2000, 20)
currentWorld.invest("005", "S001", 1000, 25)
currentWorld.invest("002", "S001", 500, 10)
currentWorld.invest("005", "S001", 10000, 15)
currentWorld.invest("002", "S001", 500, 120)
currentWorld.invest("002", "S001", -199, 5)
'''
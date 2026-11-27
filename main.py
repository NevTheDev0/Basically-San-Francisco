from simulation.Agents import Agent
from simulation.WorldConstructor import World

Agent1 = Agent("001", "Founder", 1000, 0, 100)
Agent2 = Agent("002", "Investor", 10000, 0, 0)
Agent3 = Agent("003", "Customer", 500, 100, 0)
Agent4 = Agent("004", "Customer", 200, 50, 0)

currentWorld = World(0, agents=[Agent1, Agent2, Agent3, Agent4])
currentWorld.displayWorld()
currentWorld.advanceWeek()
currentWorld.purchase(Agent1.UID, Agent2.UID, 300)
currentWorld.purchase(Agent4.UID, Agent2.UID, 300)
currentWorld.displayWorld()
currentWorld.displayTransactions()

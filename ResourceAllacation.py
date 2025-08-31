import networkx as nx
import matplotlib.pyplot as plt

p = input("Enter processes (space separated): ").split()
r = input("Enter resources (space separated): ").split()
G = nx.DiGraph()
G.add_nodes_from(p+r)

e = int(input("Enter number of edges: "))
for _ in range(e):
    u,v = input("Enter edge (from to): ").split()
    G.add_edge(u,v)

nx.draw(G, with_labels=True, node_size=2000, node_color="lightblue", arrows=True)
plt.show()

try:
    c = nx.find_cycle(G, orientation="original")
    print("Deadlock detected:", c)
except:
    print("No Deadlock")

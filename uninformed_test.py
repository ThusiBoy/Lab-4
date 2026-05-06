import networkx as nx
import matplotlib.pyplot as plt
import importlib

from bfs import bfs
from dfs import dfs

id_dfs = importlib.import_module('id-dfs')
iddfs = id_dfs.iddfs

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['G'],
    'F': [],
    'G': []
}

G = nx.DiGraph()

for node, neighbors in graph.items():
    for neighbor in neighbors:
        G.add_edge(node, neighbor)

print("BFS:", bfs(graph, 'A'))
print("DFS:", dfs(graph, 'A'))
print("IDDFS:", iddfs(graph, 'A', 3))

plt.figure(figsize=(8, 6))

pos = {
    'A': (0, 3),
    'B': (-1.5, 2),
    'C': (1.5, 2),
    'D': (-2.5, 1),
    'E': (-0.5, 1),
    'F': (1.5, 1),
    'G': (-0.5, 0)
}

nx.draw(
    G, pos,
    with_labels=True,
    node_color='lightblue',
    node_size=2000,
    font_size=12,
    font_weight='bold',
    arrows=True,
    arrowsize=20,
    edge_color='black',
    width=1.5
)

plt.title("Graph Representation")
plt.axis('off')
# plt.tight_layout()  # Removed to avoid warning

plt.show(block=False)
plt.pause(10)
input("Press Enter to close the graph window...")
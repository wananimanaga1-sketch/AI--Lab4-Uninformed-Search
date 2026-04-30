import networkx as nx
import matplotlib.pyplot as plt
from collections import deque


# ─────────────────────────────────────────
# BFS
# ─────────────────────────────────────────
def bfs(graph, start):
    visited = []
    queue = deque([start])

    while queue:
        node = queue.popleft()

        if node not in visited:
            visited.append(node)

            for neighbor in graph.get(node, []):
                if neighbor not in visited:
                    queue.append(neighbor)

    return visited


# ─────────────────────────────────────────
# DFS
# ─────────────────────────────────────────
def dfs(graph, start):
    visited = []
    stack = [start]

    while stack:
        node = stack.pop()

        if node not in visited:
            visited.append(node)

            # Reverse to keep traversal order predictable
            for neighbor in reversed(graph.get(node, [])):
                if neighbor not in visited:
                    stack.append(neighbor)

    return visited


# ─────────────────────────────────────────
# IDDFS
# ─────────────────────────────────────────
def depth_limited_search(graph, node, depth_limit, visited):
    if depth_limit < 0:
        return
    visited.append(node)

    if depth_limit == 0:
        return

    for neighbor in graph.get(node, []):
        depth_limited_search(graph, neighbor, depth_limit - 1, visited)


def iddfs(graph, start, max_depth):
    """
    Returns traversal per depth (correct IDDFS behavior)
    """
    result = {}

    for depth in range(max_depth + 1):
        visited = []
        depth_limited_search(graph, start, depth, visited)
        result[depth] = visited

    return result


# ─────────────────────────────────────────
# Graph definition (adjacency list)
# ─────────────────────────────────────────
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['G'],
    'F': [],
    'G': []
}

# ─────────────────────────────────────────
# Visualise the graph
# ─────────────────────────────────────────
G = nx.DiGraph()

for node, neighbors in graph.items():
    for neighbor in neighbors:
        G.add_edge(node, neighbor)

plt.figure(figsize=(6, 5))
pos = nx.spring_layout(G, seed=42)  # seed for reproducible layout

nx.draw(
    G, pos,
    with_labels=True,
    node_color='lightblue',
    node_size=2000,
    font_size=12,
    font_weight='bold',
    arrows=True
)

plt.title("Graph Representation")
plt.show()

# ─────────────────────────────────────────
# Run and print search results
# ─────────────────────────────────────────
print("BFS:",   bfs(graph, 'A'))
print("DFS:",   dfs(graph, 'A'))
print("IDDFS:", iddfs(graph, 'A', max_depth=3))

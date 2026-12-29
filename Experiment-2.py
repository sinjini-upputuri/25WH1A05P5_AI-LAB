# Input Graph
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'C', 'D'],
    'C': ['A', 'B', 'E'],
    'D': ['B', 'E'],
    'E': ['C', 'D']
}

# Reward points for each node
rewards = {
    'A': 6,
    'B': 9,
    'C': 4,
    'D': 12,
    'E': 7
}

visitedNodes = []
collected = []

# DFS function
def dfs(visitedNodes, graph, node):
    if node not in visitedNodes:
        print(node, end=" ")
        visitedNodes.append(node)
        collected.append(rewards[node])
        for neighbour in graph[node]:
            dfs(visitedNodes, graph, neighbour)

# Driver Code
snode = input("Enter Starting Node (A, B, C, D, or E): ").upper()

print("RESULT :")
print("-" * 20)
dfs(visitedNodes, graph, snode)

print("\nRewards Collected:", collected)
print("Total Reward:", sum(collected))

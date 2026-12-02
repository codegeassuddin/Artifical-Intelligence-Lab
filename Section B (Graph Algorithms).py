#Experiment 1: Depth First Search (DFS)
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E', 'A'],
    'C': ['F', 'G', 'A'],
    'D': ['B'],
    'E': ['B'],
    'F': ['C'],
    'G': ['C']
}

# Store visited nodes
visited = set()

def dfs(source_node):

    visited.add(source_node)

    # Display current node
    print(source_node, end=" ")

    for neighbor in graph[source_node]:
        if neighbor not in visited:
            dfs(neighbor)

print("DFS Traversal:")

source_node = input("Enter the starting node: ")

dfs(source_node)





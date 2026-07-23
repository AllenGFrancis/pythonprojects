visited = []
queue = []

# The graph is now using letters instead of numbers
graph = {
    'A' : ['C','B'],
    'B' : ['D','E'],
    'C' : ['F'],
    'D' : [],
    'E' : ['F'],
    'F' : []
}

def bfs(visited, graph, node):
    visited.append(node)
    queue.append(node)

    while queue:
        m = queue.pop(0)
        print(m,end=" "),

        for neighbour in graph[m]:
            if neighbour not in visited:
                visited.append(neighbour)
                queue.append(neighbour)

print("The BFS traversal is: ")
bfs(visited, graph, 'A')
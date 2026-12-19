graph = {
    0: [2,4],
    1: [2],
    2: [3],
    3: [],
    4: [3]
}

# Calculate indegree
indegree = {}

for vertex in graph:
    indegree[vertex] = 0

for vertex in graph:
    for neighbor in graph[vertex]:
        indegree[neighbor] += 1

print("Indegree of each vertex:")

for vertex in indegree:
    print(f"Vertex {vertex}: {indegree[vertex]}")
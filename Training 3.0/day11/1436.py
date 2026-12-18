paths = [
    ["London", "New York"],
    ["New York", "Lima"],
    ["Lima", "Sao Paulo"]
]

graph = {}

for i, j in paths:
    if i not in graph:
        graph[i] = []

    graph[i].append(j)

print(graph)
graph = {
    'A': [('B', 2), ('C', 3), ('D', 6)],
    'B': [('A', 2), ('C', 4), ('D', 5)],
    'C': [('A', 3), ('B', 4), ('D', 1)],
    'D': [('A', 6), ('B', 5), ('C', 1)]
}
"""
comments :
-----------
v=[A]           minimum=inf
"""
def prims(start):
    visited=[start]
    cost=0
    while(len(visited)<len(graph)):
        minimum=float('inf')
        for u in visited:
            for v,w in graph[u]:
                if v not in visited and w<minimum:
                    minimum=w 
                    source=u 
                    destination=v 
        visited.append(destination)
        cost+=minimum
        print(f"Added edge: {source} - {destination}, Weight: {minimum}")
    return cost

print(prims('A'))
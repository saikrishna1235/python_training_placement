graph = {
    0: [0,1],
    1: [1,2],
    2: [2,3],
    3: [3,4],
    4: [4,2]
}

def topological_sort(graph):
    d = {u: 0 for u in graph}
    for u in graph:
        for v in graph[u]:
            if u != v:          # Skip self-loop
                d[v] += 1
                
    q = [i for i in d if d[i] == 0]
    count = 0
    
    while q:
        data = q.pop(0)
        count += 1
        for i in graph[data]:
            if i != data:       # Skip self-loop
                d[i] -= 1
                if d[i] == 0:
                    q.append(i)
    print(count)
topological_sort(graph)
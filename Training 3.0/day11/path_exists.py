
graph = {
    0: [1],
    1: [2],
    2: [1,3],
    3: [2,4],
    4: [0,3] 
}

def BFS(start, end):
    q = [start]
    visited = [start]

    while q:
        data = q.pop(0)

        if data == end:
            return True

        for i in graph[data]:
            if i not in visited:
                visited.append(i)
                q.append(i)

    return False

print(BFS(0, 5))
print(BFS(0,4))

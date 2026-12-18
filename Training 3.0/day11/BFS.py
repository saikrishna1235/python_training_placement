graph = {
    0:[1,2],
    1:[0,3,4],
    2:[0,4,5],
    3:[1],
    4:[1,2],
    5:[2],
}
def BFS(start):
    q=[]
    v=[]
    q.append(start)
    v.append(start)
    while q:
        data = q.pop(0)
        print(data)
        for i in graph[data]:
            if i not in v:
                v.append(i)
                q.append(i)
BFS(0)

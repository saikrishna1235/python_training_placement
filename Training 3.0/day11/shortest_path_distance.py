graph = {
    0:[1,2],
    1:[0,3,4],
    2:[0,4,5],
    3:[1],
    4:[1,2],
    5:[2],
}
s=0
des=4
def DFS(start):
    q=[]
    v=[]
    q.append(start)
    v.append(start)
    d=0
    while q:
        vertex = q.pop(0)
        if des in v:
            print(d)
            break
        for i in graph[vertex]:
            if i not in v:
                v.append(i)
                q.append(i)
        d+=1
DFS(s)
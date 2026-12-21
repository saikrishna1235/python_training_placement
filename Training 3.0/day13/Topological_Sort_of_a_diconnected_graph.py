
V = 5
graph = {
    0: [1],
    1: [],
    2: [3],
    3: [],
    4: []
}
def topological_sort(graph):
    d={}
#    d={u:0 for u in graph}
    for u in graph:
        d[u]=0
    for u in graph:
        for v in graph[u]:
            d[v]+=1
    q=[]
    ans=[]
    for i in d:
        if d[i] == 0:
            q.append(i)
    while q:
        data=q.pop(0)
        ans.append(data)
        for i in graph[data]:
            d[i]-=1
            if d[i] == 0:
                q.append(i)
    print(ans)
topological_sort(graph)
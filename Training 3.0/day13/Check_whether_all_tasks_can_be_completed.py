graph = {
    0: [2,4],
    1: [2],
    2: [3],
    3: [],
    4: [3]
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
    print(d)
    for val in d.values():
        if val != 0:
            print(False)
    else:
        print(True) 
topological_sort(graph)
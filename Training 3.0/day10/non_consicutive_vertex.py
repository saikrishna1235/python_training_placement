size_v=int(input())
v = list(map(int,input().split()))
e = int(input())
graph = {}
for i in v:
    graph[i] = []
for i in range(e):
    v1,v2 = map((int,input().split()))
    graph[v1].append(v2)
    graph[v2].append(v1)
print(graph)
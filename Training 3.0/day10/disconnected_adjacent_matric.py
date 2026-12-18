vertex = int(input())
Edges = int(input())
graph = [[0]*vertex for i in range(vertex)]
for i in range(Edges):
    v1,v2 = map(int,input().split())
    graph[v1][v2]=1
    graph[v2][v1]=1
for i in graph:
    print(*i)
import heapq
graph = {
    1: [(3, 2)],
    2: [],
    3: [(2, 2), (5, 5)],
    5: []
}
def dijikstra(start):
    dist={i:float('inf') for i in graph}
    dist[start]=0
    q=[(0,start)]
    print(q)
    print(dist)
    while q:
        distance,vertex=heapq.heappop(q)  # dis=0, ver=1 
        if distance>dist[vertex]:
            continue
        for i , weight in graph[vertex]:
            new_dist=distance+weight
            if new_dist<dist[i]:
                dist[i]=new_dist
                heapq.heappush(q,(new_dist,i))
    return list(dist.values())
    
print(dijikstra(1))
import heapq
graph = {
    'A': [('B', 2), ('C', 5)],
    'B': [('A', 2), ('C', 3)],
    'C': [('A', 5), ('B', 3)]
}
def prims(start):
    visited={start}  #vi={A,B}
    cost=0
    q=[]  # (2,A,B)  
    for v,w in graph[start]: 
        heapq.heappush(q,(w,start,v))
        while q and len(visited)< len(graph):
            minimum,source,destination=heapq.heappop(q)
            if destination in visited:
                continue
            visited.add(destination)
            cost+=minimum
            print(source,destination,minimum)
            for v,w in graph[destination]:
                heapq.heappush(q,(w,destination,v))
    return cost
print(prims('A'))
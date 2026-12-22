import heapq
graph = {
    1: [(3, 2)],
    2: [],
    3: [(2, 2), (5, 5)],
    5: []
}
def dijikistra(start,end):
    dist={i:float('inf') for i in graph}
    dist[start]=0
    #distance,vertex,path
    q=[(0,start,[start])]
    while q:
        distance,vertex,path=heapq.heappop(q) # d=0 s=1 p=1 
        #skip if a shorter distance has already been found
        if distance>dist[vertex]:
            continue
        if(vertex==end):
            return path
        for i,weight in graph[vertex]:
            #calculate the new dist to the neighbour
            new_dist=distance+weight
            if new_dist<dist[i]:
                dist[i]=new_dist
            #insert the newdistance,neighbour and update the 
            #path in to min heap 
            # [1,3]+[5]= [1,3,5]
                heapq.heappush(q,(new_dist,i,path+[i]))
    return []
print(dijikistra(1,5))
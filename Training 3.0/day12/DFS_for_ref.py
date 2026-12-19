graph = {
    0: [1, 2],
    1: [0, 3, 4],
    2: [0, 4, 5],
    3: [1],
    4: [1, 2],
    5: [2]
}

v = []

def dfs(start):
    print(start)
    v.append(start)

    for i in graph[start]:
        if i not in v:
            dfs(i)

dfs(0)
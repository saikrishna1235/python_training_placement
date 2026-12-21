V = 5
edges = [
    (0, 3),
    (1, 3),
    (2, 4)
]

def first_executable_tasks(V, edges):
    d = {i: 0 for i in range(V)}

    for u, v in edges:
        d[v] += 1

    count = 0

    for i in d:
        if d[i] == 0:
            count += 1

    print(count)

first_executable_tasks(V, edges)
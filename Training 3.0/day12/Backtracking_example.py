def fun(n,path):
    if n == 0:
        print(path)
        return
    for i in range(1,3):
        path.append(i)
        fun(n-1,path)
        path.pop()
fun(2,[])   
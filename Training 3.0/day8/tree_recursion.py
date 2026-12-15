def fun(n):
    if n<=0:
        return 
    print("A",n)
    fun(n-1)
    print("B",n)
    fun(n-2)
    print("C",n)
fun(3)
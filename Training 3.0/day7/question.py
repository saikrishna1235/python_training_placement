def fun(a):
    if len(a) == 1:
        return a[0]
    x = fun(a[1:])
    if a[0] > x:
        return a[0]
    return x
print(fun([10,45,23,67,12]))  
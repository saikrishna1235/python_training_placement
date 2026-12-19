def num(n):
    if n == 0:
        return 
    for i in range(2):
        print("i=",i,"n=",n)
        num(n-1)
num(2)
def binary(n, s=""):
    if len(s) == n:
        print(s)
        return
    binary(n, s + "A")
    binary(n, s + "B")
n = int(input())
binary(n)
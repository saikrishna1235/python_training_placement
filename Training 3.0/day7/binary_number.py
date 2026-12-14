def binary(n, s=""):
    if len(s) == n:
        print(s)
        return
    binary(n, s + "0")
    binary(n, s + "1")
n = int(input())
binary(n)
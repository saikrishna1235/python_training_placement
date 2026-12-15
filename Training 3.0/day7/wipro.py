#consiqutive 1's should not come

def binary(n, s=""):
    if len(s) == n:
        if "11" not in s:
            print(s)
        return
    binary(n, s + "0")
    binary(n, s + "1")
n = int(input())
binary(n)
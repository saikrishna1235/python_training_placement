m=[
    [1,2,3],
    [4,5,6],
    [7,8,9]
]
# for i in range(len(m)):
#     print(m[i])
for i in range(len(m)):
    if i%2==0:
        for j in range(len(m[i])):
            print(m[i][j],end=" ")
    else:
        for j in range(len(m[i]) - 1, -1, -1):
            print(m[i][j],end=" ")
    print()

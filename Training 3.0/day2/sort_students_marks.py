n=[1,1,2,1,3]
b=[0]*8
for i in n:
    b[i]+=1
for i in range(len(b)):
    while(b[i]>0):
        print(i,end="")
        b[i]-=1
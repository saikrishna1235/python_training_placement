a=[1,1,2,1,3]
b=[0]*10
for i in a:
    b[i]+=1
for i in range(0,len(b)):
    if(b[i]!=0):
        print(i)
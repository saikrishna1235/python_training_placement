size = 5
a=[]
def heap(i,num):
    a.append(num)
    while(i>0):
        parent=(i-1)//2
        if(a[parent]>a[i]):
            a[parent],a[i] = a[i],a[parent]
        i = parent
for i in range(size):
    num = int(input())
    heap(i,num)
print(a)
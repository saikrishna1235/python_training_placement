size=5
a=[]  # 6 4 9 3 2
def heap(i,num):
    a.append(num)
    while(i>0):
        parent=(i-1)//2  
        if(a[parent]>a[i]):
            a[parent],a[i]=a[i],a[parent]
        i=parent  # i=0
newlist=[]
def heapsort():
    for i in range(len(a)):
        d=delete(0,len(a))
        newlist.append(d)
    print(newlist) 
def delete(i,size):
    delval=a[0]
    a[i]=a[size-1]
    size-=1
    a.pop()
    i=0
    while(True):
        smallest=i 
        l=(2*i)+1
        r=(2*i)+2
        if(l<size) and a[l]<a[smallest]:
            smallest=l 
        if(r<size) and a[r]<a[smallest]:
            smallest=r
        if i==smallest:
            break;
        a[i],a[smallest]=a[smallest],a[i]
        i=smallest
    return delval
for i in range(size): #0  1  2  3  4
    num=int(input())  # 6  4 9  3  2
    heap(i,num) # 4,2
heapsort()
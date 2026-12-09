# 1. Server Traffic Analysis — Google
# Difficulty: Medium | Concept: Sliding Window
# Google monitors the number of requests received by a server every minute. Given an array of request counts and an integer K, find the maximum number of requests received during any K consecutive minutes.
# Input:
# 7
# 10 25 15 40 30 20 10
# 3
# Output:
# 90
# Explanation: 15 + 40 + 30 = 85, but 40 + 30 + 20 = 90, which is the maximum.


l=[10,25,15,40,30,20,10]
k=3
sum=0
for i in range(k):
    sum+=l[i]
max=sum
for i in range(k,len(l)):
    sum=sum-l[i-k]+l[i]
    if sum>max:
        max=sum
print(max)
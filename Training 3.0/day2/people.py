people = [3,2,2,1]
people.sort()
limit = 3
start = 0
boats = 0
end = len(people)-1
weight = 0
while start <= end:
    weight = people[start]+people[end]
    if weight <= limit:
        start+=1
    end-=1
    boats+=1
print(boats)
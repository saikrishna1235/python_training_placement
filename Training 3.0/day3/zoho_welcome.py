#In x pattern print the welcome text with  
text="welcome"
for i in range(len(text)):
    for j in range(len(text)):
        if i==j or i+j==len(text)-1:
            print('*',end="")
        else:
            print(" ",end="")
    print()
        
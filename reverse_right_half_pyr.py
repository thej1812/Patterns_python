rows = int(input("Enter yoru value:"))

for i in range(rows,0,-1): # start from 0 end reverse
    for j in range(i): #print i
        print("*",end=' ') # what i want to print
    print()
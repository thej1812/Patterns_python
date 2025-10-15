rows=int(input("Enter your vale:"))
for i in range(rows,0,-1):#row reverse
    for j in range(rows-i): #move to the left
        print(" ",end=' ') #space
    for j in range(i):
        print("*",end=' ') #for stars
    print()
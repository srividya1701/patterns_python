for i in range(1,6):
    for j in range(i):
        print(i, end="")
    print()
#reverse of the above pattern
for i in range(5,0,-1):
    for j in range(i):
        print(i, end=" ")
    print()
#if we don't know the number and use n
n=int(input())
for i in range(1,n+1):
    for j in range(i):
        print(i, end=" ")
    print()
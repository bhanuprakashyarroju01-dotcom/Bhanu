n=int(input())
for i in range(1,n+1,2):
    print(" "*(n-i)+'* '*i)
for j in range(2,n+1,2):
    print(" "*j+"* "*(n-j))

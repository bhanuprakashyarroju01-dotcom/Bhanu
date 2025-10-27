n=int(input())
for i in range(1,n+1,2):
    print(" "*(n-i)+"* "*i)
for i in range(2,n+1,2):
    print(" "*(i)+"* "*(n-i))
          

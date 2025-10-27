import sys
a=int(sys.argv[1])
b=int(sys.argv[2])
c=int(sys.argv[3])
if a>b and a>c:
    print(str(a)+ " is greatest")
elif b>c:
    print(str(b)+" is greatest")
else:
    print(str(c)+" is greatest")

import sys
presread=int(sys.argv[1])
pastread=int(sys.argv[2])
units=presread-pastread
print("units",units)
if units >= 0 and units <= 200:
    print("The bill amount is",units*2)
elif units > 200 and units <=300:
    print("The bill amount is",(units-200)*2+(units%200)*4)
elif units > 300 and units <=400:
    print("The bill amount is",(units-)*2+(units%200)*4))
elif units > 400 and units <=500:
    print("The bill amount is",units*8)
elif units > 500:
    print("The bill amount is",units*10)




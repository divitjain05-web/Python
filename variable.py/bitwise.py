x=5#0101
y=3#0011
print(x & y)#1(both inputs have to be 1)
print(x | y)#7(at least one input is 1)
print(x ^ y)#6(only one input is 1)
print(~y)#-4(switches the bits of y)
print(y << 1)#6(shift left by 1 bit)
print(y >> 1)#1(shift right by 1 bit)
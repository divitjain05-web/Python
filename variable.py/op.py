x = 5
if(type(x) == int):
    print("x is an integer")
else:
    print("x is not an integer")
y = 5.5
if(type(y) != float):
    print("y is not a float")
else:
    print("y is a float")
a=20
b=20
if a is b:
    print("a and b have the same identity")
b=30
if (a is not b):
    print("a and b do not have the same identity")
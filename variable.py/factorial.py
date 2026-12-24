def factorial(x):
    #using recursion to calculate factorial
    if x == 0 or x == 1:
        return 1
    else:
        return x * factorial(x - 1)
    #display the result
print("Factorial of 0 is", factorial(0))
print("Factorial of 1 is", factorial(1))
print("Factorial of 2 is", factorial(2))
print("Factorial of 3 is", factorial(3))
print("Factorial of 4 is", factorial(4))
print("Factorial of 100 is", factorial(100))
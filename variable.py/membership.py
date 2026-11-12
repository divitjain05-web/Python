print("Enter the marks obtained by you in 5 subjects:")
mark1 =int(input())
mark2 =int(input())
mark3 =int(input())
mark4 =int(input())
mark5 =int(input())
total = mark1 + mark2 + mark3 + mark4 + mark5
average = int(total / 5)
validrange = range(0, 101)
if average not in validrange:
    print("Invalid average. Please enter marks between 0 and 100.")
elif average in range(90, 101):
    print("Grade: A1")
elif average in range(80, 90):
    print("Grade: A2")
elif average in range(70, 80):
    print("Grade: B3")
elif average in range(60, 70):
    print("Grade: B4")
elif average in range(50, 60):
    print("Grade: C5")
else:
    print("Grade: Failed")
print("Diamond pattern.")
n = int(input("Enter the number of rows: "))
if n % 2 == 0:
    halfdiamond = int(n / 2)
else:
    halfdiamond = int(n / 2) + 1
spaces = halfdiamond - 1
for i in range(1, halfdiamond + 1):
    for j in range(1, spaces + 1):
        print(end=" ")
    spaces=spaces-1
    num = 1
    for j in range(2*i - 1):
        print(end=str(num))
        num=num+1
    print()
spaces = 1
for i in range(1, halfdiamond):
    for j in range(1, spaces + 1):
        print(end=" ")
    spaces=spaces+1
    num = 1
    for j in range(2*(halfdiamond-i)-1):
        print(end=str(num))
        num=num+1
    print()
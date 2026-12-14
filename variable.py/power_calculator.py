print("=== Power Calculator ===")
base = int(input("Enter the base number: "))
exponent = int(input("Enter the exponent: "))
result=1
for i in range(1, exponent + 1):
    result *= base
    print(f"Step {i}: {result}")
print(f"{base} to the power of {exponent} is {result}")
print("=== End of Power Calculator ===")
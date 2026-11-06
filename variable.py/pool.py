print("=== Swimming Pool Entry Checker ===")
print("Answer 3 questions and I will tell you which pool you can use.\n")

age = int(input("How old are you? "))
can_swim = input("Can you swim 25 metres? (yes / no): ").lower()
adult_here = input("Is an adult with you? (yes / no): ").lower()

print()
print("=== Entry Decision ===")
print("-" * 32)

if age < 4:
    print("Toddler: splash pool only, always with an adult")
elif age < 12:
    print("Child: main pool with an adult")
elif age < 18:
    print("Teen: main pool alone if you can swim")
else:
    print("Adult: all pools open to you")

if can_swim != "yes" and can_swim != "no":
    print("Input error for swimming status")
    swim_known = False
else:
    swim_known = True

if adult_here != "yes" and adult_here != "no":
    print("Input error for adult status")
    adult_known = False
else:
    adult_known = True

if can_swim == "yes" and adult_here == "yes":
    print("Allowed in the deep pool")

if age < 13 or can_swim != "yes":
    print("Warning: you are in the shallow end")

if adult_known and adult_here != "yes":
    print("Lifeguard reminder: no adult is present")

if not swim_known or not adult_known:
    print("Refusing to decide due to invalid input")
elif age < 4:
    print("Final verdict: splash pool only")
elif age < 12:
    print("Final verdict: main pool with an adult")
elif age < 18:
    print("Final verdict: teen pool access")
else:
    print("Final verdict: full pool access")

print()
print("Have a safe swim!")
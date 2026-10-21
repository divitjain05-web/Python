import keyword

name=input("hello what is your name")
goal=input("what skill do you want to get better at?")
month=input("how many months do you want to spend learning this skill?")
daily_minutes=30
print("\nMY PERSONAL GOAL PLAN\n")
print("Name:", name)
print("Goal:", goal)
print("Target month:", month)
print("Daily practice:", daily_minutes, "minutes")
print("Status: Not started")
print("Reminder: - Practise every day!")
print("In one sentence:", name, "wants to learn", goal, "in", month, "months with", daily_minutes, "minutes of daily practice.")
print(keyword.kwlist)
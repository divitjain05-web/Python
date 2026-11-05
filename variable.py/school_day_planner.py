print("Smart School Day Planner")
print("Answer these 3 simple questions to get your school day planned out!")
day = input("What day of the week is it? (Monday-Sunday): ").strip().capitalize()
weather = input("What is the weather like today? (Sunny, Rainy, Cloudy): ")
homework = input("Do you have any homework due? (Yes/No): ").strip().lower()
print(" ")
print("Here is your school day plan for", day + ":")
if day in ["Saturday", "Sunday"]:
    print("It's the weekend! Enjoy your day off!")
elif day == "Monday":
    print("First day of the week! Get ready to tackle your tasks!")
elif day == "Friday":
    print("Last day of the school week! Finish strong!")
elif day in ["Tuesday", "Wednesday", "Thursday"]:
    print("It's a regular school day. Stay focused and productive!")
else:
    print("Invalid day entered. Please enter a valid day of the week.")
if weather == "sunny" and homework == "yes":
    print("It's a sunny day! Complete your homework before going outside!")
if weather == "rainy" or weather == "cloudy":
    print("The weather is not ideal. Pack an umbrella.")
if not homework == "yes":
    print("No homework today! Enjoy your free time!")
if weather == "sunny" and homework == "no":
    print("It's a sunny day! Enjoy your free time outside!")
if weather == "rainy" and homework == "no":
    print("It's a rainy day! Stay inside and relax!")
elif weather == "sunny" and homework == "no" and not(day in ("Saturday", "Sunday")):
    print("It's a sunny day! Enjoy your free time outside!")
elif day in ["Saturday", "Sunday"] and weather == "sunny":
    print("It's a sunny weekend! Enjoy your day off outside!")   
else:
    print("Have a great day at school!")
print("Plan completed! Have a productive and enjoyable day!")